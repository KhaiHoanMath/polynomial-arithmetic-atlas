# Central potentials on odd paths: the complete moving-factor groups

Research proof, 13 December 2026. The graph factorization is classical;
the group calculations below are proved explicitly. No claim of
historical priority is made.

<span id="central-odd-path-power-groups-theorem"></span>

## 1. The family and every geometric group

Define
\[
 P_0(Z)=1,\quad P_1(Z)=Z,\quad
 P_{j+1}(Z)=ZP_j(Z)-P_{j-1}(Z),\qquad
 D_n(Z)=P_n(Z)-P_{n-2}(Z)=2T_n(Z/2).
 \tag{1.1}
\]
Here \(n\ge2\), so every index is nonnegative. For \(d,m\ge1\), a
fixed \(B\in\mathbb C\), and an indeterminate \(T\), put
\[
 F_{n,d,m,B}(X,T)=D_n(B+X^d)-T^mP_{n-1}(B+X^d).
 \tag{1.2}
\]
At \(d=m=1,B=0\), this is the moving factor for a central potential
on the path with \(2n-1\) vertices. The full graph characteristic
polynomial has the fixed factor \(P_{n-1}\); the theorem concerns the
irreducible moving factor (1.2), not that reducible full polynomial.

Define the explicit integer
\[
 h=\begin{cases}
 d,&P_{n-1}(B)=0,\\
 \gcd(d,m),&D_n(B)=0,\\
 1,&D_n(B)P_{n-1}(B)\ne0.
 \end{cases}
 \tag{1.3}
\]
The two polynomials in (1.3) are coprime, so these cases are disjoint.

**Theorem 1.** For every \(n\ge2,d,m\ge1\) and \(B\in\mathbb C\),
(1.2) is irreducible over \(\mathbb C(T)\) of degree \(nd\). Label
its roots by \((i,j)\), with \(1\le i\le n\) and
\(j\in\mathbb Z/d\mathbb Z\). Its geometric group consists exactly of
\[
 (i,j)\longmapsto(\pi(i),j+e_i),\qquad
 \pi\in S_n,\quad e\in(\mathbb Z/d\mathbb Z)^n,
 \quad \sum_i e_i\equiv0\pmod h.
 \tag{1.4}
\]
Thus
\[
 G^{\rm geom}_{n,d,m,B}
 =\ker\left((\mathbb Z/d\mathbb Z)^n
       \xrightarrow{\sum}\mathbb Z/h\mathbb Z\right)\rtimes S_n,
 \qquad |G^{\rm geom}_{n,d,m,B}|=\frac{n!d^n}{h}.
 \tag{1.5}
\]
In particular every unpowered moving factor has group \(S_n\). The
conditions in (1.3) evaluate the entire relation module; they do not
leave a square-class rank or a further group computation unresolved.

## 2. Every arithmetic group for rational shifts

Assume \(B\in\mathbb Q\). The following three cases give the complete
root action over \(\mathbb Q(T)\), its order, and the exact constant
field of the splitting field.

### 2.1. Ordinary rational shifts

If \(D_n(B)P_{n-1}(B)\ne0\), the arithmetic group consists of all
\[
 (i,j)\longmapsto(\pi(i),cj+e_i),\qquad
 \pi\in S_n,\quad c\in(\mathbb Z/d\mathbb Z)^\times,
 \quad e\in(\mathbb Z/d\mathbb Z)^n.
 \tag{2.1}
\]
Its order is \(n!d^n\varphi(d)\), and its constant field is exactly
\(\mathbb Q(\zeta_d)\).

### 2.2. Rational zeros of the numerator

These occur exactly when \(B=0\) and \(n=2k+1\) is odd. Put
\[
 \epsilon=(-1)^k,\quad h=\gcd(d,m),\qquad
 \ell=\begin{cases}d,&\epsilon=1,\\
                    \operatorname{lcm}(d,2h),&\epsilon=-1.
       \end{cases}
 \tag{2.2}
\]
The arithmetic group consists precisely of
\[
 (i,j)\longmapsto(\pi(i),cj+e_i),\qquad
 \pi\in S_n,\quad c\in(\mathbb Z/\ell\mathbb Z)^\times,
 \tag{2.3}
\]
where \(c\) is reduced modulo \(d\) in the action, and
\[
 \sum_i e_i\equiv
 \begin{cases}0,&\epsilon=1,\\(c-1)/2,&\epsilon=-1
 \end{cases}\pmod h.
 \tag{2.4}
\]
The quotient \((c-1)/2\) is well defined modulo \(h\), since
\(2h\mid\ell\) in the second case. The constant field is exactly
\(\mathbb Q(\zeta_\ell)\), and the order is
\[
 \frac{n!d^n}{h}\varphi(\ell).
 \tag{2.5}
\]

### 2.3. Rational zeros of the denominator

These and their constant root products are exactly
\[
\begin{array}{c|c|c}
 B&\text{degree condition}&\epsilon=(-1)^nD_n(B)\\\hline
 0&n=2k&2(-1)^k\\
 1&n=3k&2\\
 -1&n=3k&2(-1)^k.
\end{array}
 \tag{2.6}
\]
Here \(h=d\). Choose \(\lambda\) with \(\lambda^d=\epsilon\), and
put
\[
 K=\mathbb Q(\zeta_d,\lambda),\qquad
 \kappa_d=\begin{cases}2,&8\mid d,\\1,&8\nmid d.
                    \end{cases}
 \tag{2.7}
\]
The constant field is exactly \(K\), with explicitly evaluated degree
\[
 [K:\mathbb Q]=\frac{d\varphi(d)}{\kappa_d}.
 \tag{2.8}
\]
To give the full arithmetic root action, take \(\pi\in S_n\),
\(c\in(\mathbb Z/d\mathbb Z)^\times\), and
\(e\in(\mathbb Z/d\mathbb Z)^n\). The permutation is again
\((i,j)\mapsto(\pi(i),cj+e_i)\). If \(8\nmid d\), there is no
restriction on \(e\). If \(8\mid d\), its one restriction is
\[
 (-1)^{\sum_i e_i}=\chi_\epsilon(c),\qquad
 \chi_2(c)=(-1)^{(c^2-1)/8},\quad
 \chi_{-2}(c)=(-1)^{(c-1)/2+(c^2-1)/8}.
 \tag{2.9}
\]
These expressions depend only on \(c\bmod8\). The arithmetic order is
\[
 |G^{\rm arith}_{n,d,m,B}|=
            \frac{n!d^n\varphi(d)}{\kappa_d}.
 \tag{2.10}
\]
This completes the statement, including the radical constant fields
that occur at these shifts. In particular, the only rational shifts
requiring an exceptional row are \(0,1,-1\), with the degree
conditions explicitly listed above. All statements retain the independent
parameter \(T\); numerical specializations need not retain the group.

## 3. The classical graph factorization

Let \(A_{2n-1}\) be the adjacency matrix of the unweighted path on
\(2n-1\) vertices, numbered in order. Expansion in its central diagonal
entry gives
\[
 \det(ZI-A_{2n-1}-tE_{nn})
 =P_{2n-1}(Z)-tP_{n-1}(Z)^2.
 \tag{3.1}
\]
The sine formula for Chebyshev polynomials gives
\[
 P_{2n-1}=P_{n-1}(P_n-P_{n-2})=P_{n-1}D_n.
\]
Thus (3.1) factors exactly as
\[
 P_{n-1}(Z)\bigl(D_n(Z)-tP_{n-1}(Z)\bigr).
 \tag{3.2}
\]
The fixed and moving factors are coprime for every value of \(t\),
because \(D_n\) and \(P_{n-1}\) are coprime. This is also the
central-only specialization of Kempton--Lippner--Yau, Lemma 3.2,
equations (3) and (5), where symmetric potentials on odd paths are
factored according to the reflection eigenspaces. The determinant
identity is reproduced here to fix the sign and normalization.

## 4. A half-plane argument proves every base group is symmetric

Put
\[
 f_n(Z)=\frac{D_n(Z)}{P_{n-1}(Z)}
       =Z-2\frac{P_{n-2}(Z)}{P_{n-1}(Z)}.
 \tag{4.1}
\]
The roots of \(D_n\) are
\(2\cos((2j-1)\pi/(2n))\), \(1\le j\le n\); those of
\(P_{n-1}\) are \(2\cos(j\pi/n)\), \(1\le j<n\). These sets
are simple and disjoint. Thus the map has degree \(n\), all its poles
are simple, and it is unramified over both zero and infinity.

The partial fraction formula is
\[
 f_n(Z)=Z-\sum_{j=1}^{n-1}\frac{w_j}{Z-\lambda_j},\qquad
 \lambda_j=2\cos(j\pi/n),\quad
 w_j=\frac4n\sin^2(j\pi/n)>0.
 \tag{4.2}
\]
Consequently \(\operatorname{Im}f_n(Z)\) has the same sign as
\(\operatorname{Im}Z\), and \(f_n'(Z)>0\) on the real axis away
from its poles. Every critical point and its value are nonreal and lie
in the same open half-plane.

The elementary Chebyshev differential identities
\[
 D_n'=nP_{n-1},\qquad
 (4-Z^2)D_n''-ZD_n'+n^2D_n=0
\]
give the exact rational identity
\[
 (4-Z^2)f_n'=n(4-Z^2)+nf_n^2-Zf_n.
 \tag{4.3}
\]
If \(Z\) is critical with critical value \(t\), then
\[
 nZ^2+tZ-nt^2-4n=0.
 \tag{4.4}
\]
If two distinct critical points had this same value, their sum would be
\(-t/n\). Their imaginary parts both have the sign of
\(\operatorname{Im}t\), whereas \(-t/n\) has the opposite sign.
This is impossible. Each branch value therefore has at most one
critical preimage.

Differentiating (4.3) and imposing \(f_n'=0\) gives
\[
 (4-Z^2)f_n''=-2nZ-t.
 \tag{4.5}
\]
The right side cannot vanish, because \(Z=-t/(2n)\) again violates
the common half-plane condition. The real points \(Z=\pm2\) are
not critical, by (4.2). Hence every critical point is simple, and every
branch value has exactly one double preimage and no other ramification.
The branch cycles are single transpositions.

The generic equation \(D_n(Z)-tP_{n-1}(Z)\) is irreducible over
\(\mathbb C(t)\): it is linear in \(t\) with coprime coefficients,
or equivalently it is the degree-\(n\) equation of the rational map
(4.1). Its monodromy is transitive and generated by transpositions,
therefore equals \(S_n\). Over \(\mathbb Q(t)\), its arithmetic
group lies in \(S_n\) and contains this geometric group. Equality
shows that the seed splitting field is regular over \(\mathbb Q\).

## 5. All coordinate and parameter powers

Here is the complete relation calculation, also recorded in the rational
pencil lemma in the companion zero-base big-q-Hermite note. It is
included so that the present group calculation is independently readable.

Let \(L\) be the spectral splitting field over \(\mathbb C(t)\),
with roots \(y_1,\ldots,y_n\), and put \(w_i=y_i-B\). At a place
above infinity normalized by \(v(t)=-1\), exactly one spectral root
has a simple pole; every other root tends to a distinct simple root of
\(P_{n-1}\). The field \(L\) is unramified there.

If \(P_{n-1}(B)\ne0\), the valuation vector of the \(w_i\) has
one entry \(-1\) and all other entries zero. Transitivity of \(S_n\)
supplies every location of that entry. Thus
\(\prod_iw_i^{u_i}\in L^{\times d}\) implies \(u_i=0\pmod d\)
for every \(i\). These root differences are fully independent modulo
\(d\)-th powers.

If \(P_{n-1}(B)=0\), the valuation vector has one entry \(-1\),
one entry \(+1\), and all other entries zero. The simple zero follows
from the expansion at that simple denominator root. Double transitivity
of \(S_n\) supplies every ordered pair of distinct positions.
Consequently every relation has all \(u_i\) equal modulo \(d\).
Conversely
\[
 \prod_iw_i=(-1)^n\bigl(D_n(B)-tP_{n-1}(B)\bigr)
            =(-1)^nD_n(B)
 \tag{5.1}
\]
is a nonzero constant. The exact relation subgroup is therefore the
constant vectors, and Kummer duality gives the kernel
\(\sum e_i=0\pmod d\).

When \(D_n(B)\ne0\), the full coordinate-power splitting field is
unramified above \(t=0\): there the spectral roots are simple and the
\(w_i\) are nonzero units. Every nontrivial intermediate extension of
\(\mathbb C(T)/\mathbb C(t)\), \(t=T^m\), is ramified at zero.
The two fields are linearly disjoint, so parameter powers preserve the
complete group in these cases.

It remains to consider \(D_n(B)=0\). Now
\[
 \prod_iw_i=\epsilon t,\qquad
 \epsilon=(-1)^{n+1}P_{n-1}(B)\ne0.
 \tag{5.2}
\]
The \(w_i\) are independent modulo \(d\)-th powers before the
parameter change, and the spectral field remains disjoint from the
cyclic parameter extension. If a relation after that extension is
\(\prod_iw_i^{u_i}=z^d\), the generator
\(\tau(T)=\zeta_mT\) satisfies \(\tau(z)/z\in\mu_d\). Thus
\(z\) is a cyclic eigenvector, and the eigenspace decomposition
\(L(T)=\bigoplus_{j=0}^{m-1}LT^j\) gives
\(z=vT^j\), with \(v\in L\), \(0\le j<m\), and \(m\mid jd\).
Equation (5.2) and the earlier independence imply
\[
 u_i\equiv jd/m\pmod d\qquad\text{for every }i.
\]
The permitted residues \(jd/m\) are exactly the multiples of
\(d/h\), with \(h=\gcd(d,m)\). Conversely (5.2) supplies every
such relation. The exact relation subgroup is generated by
\((d/h)(1,\ldots,1)\), whose annihilator is
\(\sum_i e_i=0\pmod h\).

Choose radicals \(\beta_i^d=w_i\). In the denominator-root case,
normalize their product to one chosen constant \(d\)-th root of (5.1).
In the numerator-root case, normalize them so that
\[
 (\prod_i\beta_i)^{d/h}=\delta T^{m/h},\qquad
 \delta^h=\epsilon.
 \tag{5.3}
\]
Over complex constants every spectral permutation has lifts only subject
to the displayed sum condition. The full Kummer kernel already has
\(d^n/h\) elements, so the upper permutation bound has exactly the
extension degree. Equality gives (1.4) and (1.5), including the stated
split action. It is transitive: any desired change in one coordinate
can be balanced in another, since \(n\ge2\). This proves all the
irreducibility assertions.

## 6. Every rational exceptional shift

The polynomials in (1.1) are monic with integer coefficients. Every
rational root is therefore an integer. All roots lie strictly between
\(-2\) and \(2\), so only \(-1,0,1\) need be considered. The
trigonometric formulas give
\[
 D_n(0)=2\cos(n\pi/2),\quad
 D_n(1)=2\cos(n\pi/3),\quad
 D_n(-1)=2\cos(2n\pi/3).
\]
The last two never vanish; the first vanishes exactly for odd \(n\).
For \(n=2k+1\), \(P_{n-1}(0)=(-1)^k\), yielding (2.2).
The denominator values vanish at zero exactly for even \(n\), and
at \(\pm1\) exactly when \(3\mid n\). Substitution in the cosine
formulas gives exactly the signs and magnitudes in (2.6). This proves
that the arithmetic case list is exhaustive.

## 7. The explicit radical constant fields

We prove the number-field calculation needed for (2.7)--(2.9).

**Lemma.** For \(d\ge1\), \(\epsilon\in\{2,-2\}\),
\(E=\mathbb Q(\zeta_d)\), and \(\lambda^d=\epsilon\),
\[
 [E(\lambda):E]=d/\kappa_d.
 \tag{7.1}
\]
The group over \(\mathbb Q\) acts by
\(\zeta_d\mapsto\zeta_d^c\),
\(\lambda\mapsto\zeta_d^k\lambda\). Every pair \((k,c)\)
occurs if \(8\nmid d\); otherwise the pairs are exactly those with
\((-1)^k=\chi_\epsilon(c)\).

**Proof.** The ramification index of two in \(E\) is a power of two.
Thus an odd prime \(p\) cannot satisfy \(\epsilon\in E^{\times p}\):
the valuation of \(\epsilon\) at a prime above two is that ramification
index, which is not divisible by \(p\). Furthermore no fourth root of
\(2\) or \(-2\) lies in an abelian extension of \(\mathbb Q\).

For \(2\), choose the positive fourth root. Its degree-four field is
real, by Eisenstein's criterion, and lacks its nonreal conjugates, so
it is not Galois. For \(-2\), if a fourth root \(\alpha\) generated
a Galois field of degree four, that field would contain \(i\), as the
ratio of two roots, and \(\alpha^2=\sqrt{-2}\). It would therefore
be \(\mathbb Q(i,\sqrt2)\). But the automorphism of this biquadratic
field fixing \(i\) and negating \(\sqrt2\) would send \(\alpha\)
to \(\pm i\alpha\); its square would then send \(\alpha\) to
\(-\alpha\), contradicting its order two. Every subfield of a finite
abelian extension is Galois, so neither quartic root field can be
contained in \(E\). If a nonpositive fourth root of \(2\) were
contained in \(E\), its rational conjugate field would also be a
Galois subfield, giving the same contradiction.

The only possible nontrivial power extraction of \(\epsilon\) inside
\(E\), with exponent dividing \(d\), is therefore a square root.
Both \(\mathbb Q(\sqrt2)\) and \(\mathbb Q(\sqrt{-2})\) are the
quadratic conductor-eight subfields of \(\mathbb Q(\zeta_8)\).
The intersection formula for cyclotomic fields shows that either is
contained in \(E\) exactly when \(8\mid d\). This also follows by
comparing \(\mathbb Q(\zeta_8)\cap E\) with
\(\mathbb Q(\zeta_{\gcd(8,d)})\), which is respectively
\(\mathbb Q\), \(\mathbb Q(i)\), or \(\mathbb Q(\zeta_8)\).

For completeness, the degree conclusion does not need an irreducibility
criterion for general binomials. Since \(\mu_d\subset E\),
\(E(\lambda)/E\) is cyclic, with group a subgroup of \(\mu_d\).
If its order is \(q\mid d\), then \(\lambda^q\in E\), so
\(\epsilon\in E^{\times(d/q)}\). Conversely an extraction of an
\(e\)-th root in \(E\), where \(e\mid d\), bounds the degree by
\(d/e\). The preceding paragraph therefore gives exactly (7.1).

When \(8\mid d\), choose \(\lambda\) so that
\(\lambda^{d/2}=\sqrt\epsilon\). The cyclotomic automorphism
\(c\) acts on this square root by the character
\(\chi_\epsilon(c)\) in (2.9), as follows directly from
\(\sqrt2=\zeta_8+\zeta_8^{-1}\) and
\(\sqrt{-2}=i\sqrt2\). Thus its permitted image
\(\zeta_d^k\lambda\) has exactly the parity condition claimed.
The number of pairs is \(d\varphi(d)/\kappa_d\), equal to the field
degree already proved, so no further restriction is possible. This
proves the lemma.

## 8. Arithmetic descent and absence of additional constants

In the ordinary case, the splitting field contains \(\zeta_d\),
while the arithmetic action is contained in (2.1). The geometric
subgroup has order \(n!d^n\), and the visible constants have degree
\(\varphi(d)\). Their product attains the upper permutation bound.
This proves equality and excludes all additional constants.

At a numerator zero, (5.3) can be normalized with \(\delta=1\)
when \(\epsilon=1\), and with \(\delta=\zeta_{2h}\) when
\(\epsilon=-1\). Thus the splitting field contains exactly the
candidate constants of (2.2). Applying an arithmetic automorphism to
(5.3) gives (2.4). The upper bound has order (2.5); the geometric
degree times the degree of these visible constants attains it. There
are consequently no additional constants or permutation restrictions.

At a denominator zero, normalize \(\prod_i\beta_i=\lambda\),
where \(\lambda^d=\epsilon\). The splitting field contains the full
field \(K\) in (2.7). An arithmetic automorphism sends the product to
\(\zeta_d^{\sum e_i}\lambda\), so the lemma imposes exactly (2.9).
The upper permutation bound is (2.10). The geometric degree is
\(n!d^{n-1}\), and multiplying it by the explicitly evaluated degree
of \(K\) again attains that bound. This proves both the full action
and the exact constant field for every \(d,m\), completing the proof.

## 9. Examples and explicit native-shift formulas

At \(B=0\), all even \(n=2k\) have geometric group
\(\{\sum e_i=0\pmod d\}\rtimes S_n\). Their constants are
\(\mathbb Q(\zeta_d,[2(-1)^k]^{1/d})\), and their arithmetic
orders are \(n!d^n\varphi(d)/\kappa_d\), independently of \(m\).
All odd \(n=2k+1\) have (1.5) with \(h=\gcd(d,m)\), and their
arithmetic constants and actions are exactly (2.2)--(2.5).

| Parameters | Polynomial | Geometric order | Arithmetic order | Constants |
|---|---|---:|---:|---|
| \(n=2,d=1,B=0\), any \(m\) | \(X^2-T^mX-2\) | 2 | 2 | \(\mathbb Q\) |
| \(n=2,d=2,B=0\), any \(m\) | \(X^4-T^mX^2-2\) | 4 | 8 | \(\mathbb Q(\sqrt{-2})\) |
| \(n=2,d=4,B=0\), any \(m\) | \(X^8-T^mX^4-2\) | 8 | 64 | \(\mathbb Q(i,\sqrt[4]{-2})\) |
| \(n=2,d=8,B=0\), any \(m\) | \(X^{16}-T^mX^8-2\) | 16 | 256 | \(\mathbb Q(\zeta_8,\sqrt[8]{-2})\) |
| \(n=3,d=2,m=1,B=0\) | \(X^6-TX^4-3X^2+T\) | 48 | 48 | \(\mathbb Q\) |
| \(n=3,d=2,m=2,B=0\) | \(X^6-T^2X^4-3X^2+T^2\) | 24 | 48 | \(\mathbb Q(i)\) |

The first row has a reducible specialization at \(T=1,m=1\), namely
\(X^2-X-2=(X-2)(X+1)\). This illustrates why the parameter's
transcendence is part of the theorem.

## 10. Sources and verification scope

1. M. Kempton, G. Lippner, and S.-T. Yau, *Perfect state transfer on
   graphs with a potential*, Quantum Information and Computation **17**
   (2017), 303--327,
   [DOI 10.26421/QIC17.3-4-7](https://doi.org/10.26421/QIC17.3-4-7),
   [arXiv:1611.02093v2](https://arxiv.org/abs/1611.02093).
   Lemma 3.2 supplies the established path recurrence and reflection
   factorization. The paper is not cited for the Galois groups above.
2. NIST DLMF [§18.8](https://dlmf.nist.gov/18.8) and
   [§18.9](https://dlmf.nist.gov/18.9), for the classical Chebyshev
   differential equation, recurrence and derivatives. The identities
   needed here are displayed and derived in the monic normalization.
3. H. W. Lenstra, *Galois Groups of Radical Extensions*,
   [Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
   for Kummer duality after the entire relation subgroup is evaluated.
4. The companion Atlas proof *Continuous big q-Hermite at zero base:
   all shifts and both coordinate powers*, Lemma 2, records the general
   consecutive-degree rational-pencil criterion. Section 5 above
   reproduces its valuation and cyclic-eigenvector argument for this
   family. The present additional seed computation is the half-plane
   critical-point proof in Section 4; the additional arithmetic input
   is the completely evaluated radical constant field in Section 7.

No finite computation is used to infer an all-degree statement. The exact
replay `verify_central_odd_path.py` passed: 24 independent graph
determinants, 24 fixed/moving factorizations, 24 derivative identities,
24 Chebyshev differential equations, 24 rational critical-point
identities, 24 squarefree/coprime fiber checks, all 72 rational shift
evaluations in degrees 2 through 25, 11 squarefree discriminants through
degree 12, 138 explicit geometric/arithmetic permutation-group cases,
and 12 cyclotomic character checks at exponents 8, 16, 24, 32, 40 and 48.
The output is `central_odd_path_verification.json`. Independent
mathematical review checked the seed branch argument, the full relation
calculation, the rational shift list and the radical constant fields,
without finding a substantive gap.
