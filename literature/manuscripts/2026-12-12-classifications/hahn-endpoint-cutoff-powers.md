# Endpoint Hahn groups after simultaneous powers

## Eighteen ordered shapes {#hahn-endpoint-cutoff-powers-theorem}

Write \(H_n^{(\alpha,\beta)}(x,N)\) for the monic Hahn polynomial
\[
\frac{(\alpha+1)_n(-N)_n}{(n+\alpha+\beta+1)_n}
{}_3F_2\!\left(\begin{matrix}-n,n+\alpha+\beta+1,-x\\
\alpha+1,-N\end{matrix};1\right).
\]
All factors \((-N)_n/(-N)_j\) are canceled in the finite sum.
Fix integers \(d,B\ge1\), keep \(Y\) transcendental and take
\[
(\alpha,\beta)\in\{(j,0),(0,j):1\le j\le9\}.
\]

**Theorem.** For every \(n\ge2\), the polynomial
\[
H_n^{(\alpha,\beta)}(X^d,n-1+Y^B)
\tag{1}
\]
is irreducible of degree \(nd\) over both indicated fields. Its
geometric and arithmetic groups are
\[
\begin{aligned}
G_{\mathbb C(Y)}&=C_d^n\rtimes S_n,\\
G_{\mathbb Q(Y)}&=C_d^n\rtimes
   \bigl(S_n\times(\mathbb Z/d\mathbb Z)^\times\bigr).
\end{aligned}
\tag{2}
\]
The exact algebraic constants over \(\mathbb Q\) are
\(\mathbb Q(\zeta_d)\). On roots labeled by
\((i,a)\in\{1,\ldots,n\}\times\mathbb Z/d\mathbb Z\), an element
\((v,\sigma,u)\) acts by \((i,a)\mapsto(\sigma i,ua+v_{\sigma i})\).
The geometric subgroup has \(u=1\). The [degree-one formula](#linear-case)
below describes all factorizations and the action on all roots when
\(n=1\). The degree-zero member is \(1\).

For \(B=1\) the change of cutoff is linear, and the
[endpoint Hahn group theorem](hahn-fixed-endpoint-complete-groups.html)
gives the result for every \(n\ge1\). We use its base group
\(S_n\) at \(d=1\) here. Its proof covers the exceptional quadratic
and cubic Jacobi limits separately. For \(B>1\) the cutoff change
ramifies at the very point where the original proof produced a
cyclic rotation. A second grid fiber will supply the rotation.

## A second squarefree grid {#second-grid}

The following lemma also gives the radical kernel for two larger
unequal-shape families. Take \(n\ge2\) and \(\alpha\ne\beta\) in
either of the ranges

* real \(\alpha,\beta>-1\), or
* \((\alpha,\beta)=(-\ell_1-1,-\ell_2-1)\) with positive integers
  \(\ell_i\ge n\), as in the [Iliev–Xu theorem](iliev-xu-hahn-irreducibility.html).

**Lemma.** For some \(q\in\{n-2,n-3\}\) with \(q\ge0\), the
polynomial \(H_n^{(\alpha,\beta)}(x,q)\) has simple roots, exactly
one of them zero. The zero root has order one as a branch in \(N-q\).

**Proof.** Let \(L=2n+\alpha+\beta\) and
\(D=\alpha-\beta\). Then \(|D|<|L|\). Indeed in the first range
\(\alpha+n,\beta+n\) are both positive, and in the second they are
both negative. By reflection we may orient the pair so that \(D/L<0\).
For each integer \(0\le q<n\), reflection \(x\mapsto q-x\)
preserves the grid \(\{0,\ldots,q\}\).

Use the [monic recurrence](hahn-fixed-shape-irreducibility.html)
with diagonal \(b_j\) and adjacent products \(\gamma_j\).
Its rational formulas also hold in the negative range by the
[Iliev–Xu specialization](iliev-xu-hahn-irreducibility.html#unequal-shapes).
At \(N=n-2\) the last adjacent product vanishes, giving
\[
\begin{aligned}
H_n(x,n-2)&=\prod_{i=0}^{n-2}(x-i)\,(x-c),\\
c=b_{n-1}(n-2)&=\frac{n-2}{2}-\frac{nD}{2L}
              =n-1-\frac{n(n+\alpha)}L.
\end{aligned}
\tag{3}
\]
Since \((n-2)/2<c<n-1\), this is a squarefree fiber unless
\(t=n-1-c=n(n+\alpha)/L\) is an integer. If there is a collision,
\(1\le t<n/2\) and \(n\ge3\). Thus \(N=n-3\) is available.

In this latter fiber the remaining block is quadratic. Substitute
\(\alpha=tL/n-n\) and \(\beta=(n-t)L/n-n\) in the coefficients.
At \(N=n-3\) this gives
\[
\begin{aligned}
b_{n-1}-b_{n-2}&=\frac{(n-2t)(L-2n)}{n(L-2)},\\
\gamma_{n-1}
&=-\frac{(n-1)(L-n-1)(tL-n)((n-t)L-n)}
 {n^2(L-2)^2(L-1)} .
\end{aligned}
\tag{4}
\]
The discriminant of this quadratic is therefore
\[
\Delta=(b_{n-1}-b_{n-2})^2+4\gamma_{n-1}
      =1-\frac{4t(n-t)(L-n)}{n(L-1)}.
\tag{5}
\]
For \(\alpha,\beta>-1\) we have \(tL=n(n+\alpha)>n(n-1)\),
and \(t\le(n-1)/2\) forces \(L>2n\). For the negative shapes
\(L<0\). Either way \((L-n)/(L-1)>1/2\). Since \(t(n-t)\ge n-1\)
and \(n\ge3\), the subtracted term in (5) is larger than
\(2(n-1)/n>1\). The two tail roots are distinct nonreal numbers,
disjoint from the grid. This supplies a squarefree fiber.

For either ordering the grid contains zero, and
\[
H_n(0,N)=\frac{(\alpha+1)_n}{(n+\alpha+\beta+1)_n}(-N)_n
\]
has a simple zero at each grid cutoff. As all other roots in the
chosen fiber are nonzero, the single vanishing branch has order one.
\(\square\)

## The radical kernel and constants {#unequal-kernel}

For either range in the lemma let \(K=\mathbb Q(\alpha,\beta)\)
and let \(G\) be the geometric group of \(H_n(x,N)\) over
\(\mathbb C(N)\). It is transitive by
[fixed real shape irreducibility](hahn-fixed-shape-irreducibility.html)
or [Iliev–Xu irreducibility](iliev-xu-hahn-irreducibility.html).
The base arithmetic group over \(K(N)\) is also \(G\). Indeed at
\(N=n-1\) the roots are \(0,1,\ldots,n-1\). Hensel lifting embeds
the splitting field in \(K((N-n+1))\), whose elements algebraic over
\(K\) belong to \(K\). This last assertion follows by differentiating
a separable minimal polynomial. Thus the base splitting field is
regular over \(K\).

Over \(\mathbb C\) the cyclic extension \(Y^B=N-n+1\) is totally
ramified at the split cutoff. The base splitting field is unramified
there. Their intersection is trivial over \(\mathbb C(N)\), since
every nontrivial subextension of the cyclic cover is ramified there.
The base group therefore remains \(G\) after the cutoff power.
The arithmetic base group remains \(G\) as well, by the same split
fiber at \(Y=0\).

Now take \(q\) from the lemma. Above \(N=q\) the map from \(Y\) is
unramified, since \(q\ne n-1\). At such a point the base roots
lift to power series over \(\mathbb C\), with one root of valuation
one and all others units. The units have \(d\)-th roots in the same
power series ring. Adjoining a \(d\)-th root of the vanishing branch
is totally ramified of degree \(d\). Inertia therefore rotates just
one block. Conjugating by lifts of the transitive group \(G\)
supplies all independent rotations, proving the first of the formulas
\[
\begin{aligned}
G_{\mathbb C(Y)}&=C_d^n\rtimes G,\\
G_{K(Y)}&=C_d^n\rtimes
 \bigl(G\times\operatorname{Gal}(K(\zeta_d)/K)\bigr).
\end{aligned}
\tag{6}
\]
For the second, the ratios of roots within a single block supply
\(\zeta_d\). Over \(K(\zeta_d)(Y)\) adjoining the base roots and one
radical per block gives degree at most \(|G|d^n\), already attained
over \(\mathbb C(Y)\). Thus there are no additional constants.
The arithmetic root action embeds in the second displayed group
by the labeling of (2), and the orders agree.

At the eighteen ordered endpoint shapes the known base group
is \(S_n\), so (6) proves (2). At other shapes formula (6) reduces
the question to the unpowered base group.

## The linear case {#linear-case}

For an endpoint shape put \(c=(\alpha+1)/(\alpha+\beta+2)\), a
positive rational number. At \(n=1\) the polynomial is
\(X^d-cY^B\). Define
\[
g=\gcd(d,B),\qquad D_0=d/g,\qquad H=B/g,\qquad
F=\mathbb Q(\zeta_d),\qquad w=c^{1/g}>0.
\]

**Factors.** Over \(\mathbb C(Y)\) there are \(g\) factors
\[
X^{D_0}-\zeta_g^i wY^H,\qquad 0\le i<g,\quad \zeta_g=\zeta_d^{D_0}.
\]
Each is irreducible by the valuation at \(Y=0\), since
\(\gcd(D_0,H)=1\). Over \(\mathbb Q(Y)\), group these factors
according to the conjugacy orbits of the roots of \(Z^g-c\). Each
product is irreducible, since every rational factor must be a union
of full orbits. In particular, write \(s=\gcd_{p:\,v_p(c)\ne0}|v_p(c)|\),
where the primes run through the numerator and denominator. Here
\(0<c<1\). Irreducibility over \(\mathbb Q(Y)\) is equivalent to
\(\gcd(g,s)=1\). Indeed, a prime dividing both yields a difference of
powers. Conversely, if \(k=[\mathbb Q(w):\mathbb Q]\), taking norms
in \(w^g=c\) gives \(g\mid k v_p(c)\) for every prime. Coprimality
then forces \(k=g\).

**Permutation group.** Put \(E=F(w)\) and let \(h\) be the largest
divisor of \(g\) with \(c^{1/h}\in F\), using the positive root.
This test is finite. For example one may factor \(Z^h-c\) over the
cyclotomic field and check for the positive real root. The exact
constant field is \(E\). Label the roots by \(\zeta_d^i T\), with
\(T^{D_0}=wY^H\). The geometric action consists of translations by
multiples of \(g\) in \(\mathbb Z/d\mathbb Z\). The arithmetic action
consists of all maps
\[
i\longmapsto ui+v,\qquad
u\in(\mathbb Z/d\mathbb Z)^\times,\quad v\in\mathbb Z/d\mathbb Z,
\]
satisfying
\[
\zeta_h^v=\frac{\sigma_u(c^{1/h})}{c^{1/h}},\qquad
\zeta_h=\zeta_d^{d/h},\qquad \sigma_u(\zeta_d)=\zeta_d^u.
\tag{7}
\]

To see this, the splitting field is \(E(Y)(T)\), of degree \(D_0\)
over \(E(Y)\) even over algebraically closed constants. This gives
the constants and the geometric action. The group of \(E/F\) acts
by multiplying \(w\) by roots of unity in \(\mu_g\). If its order
is \(e\), its image is \(\mu_e\), so \(w^e=c^{1/(g/e)}\in F\).
Conversely \(w^{g/h}=c^{1/h}\in F\) implies \(e\mid g/h\).
Maximality of \(h\) now gives \(e=g/h\). Any arithmetic automorphism
sends \(T\) to \(\zeta_d^vT\) and acts on \(F\) by some \(\sigma_u\).
Applying this to \(T^{d/h}/Y^{B/h}=c^{1/h}\) forces (7). Each
\(\sigma_u\) extends to the splitting field, and for each \(u\)
exactly \(d/h\) translations satisfy (7). Their total number is
\(\varphi(d)d/h=[E:\mathbb Q]D_0\), proving sufficiency.

For example, \((\alpha,\beta)=(0,2)\) and \(d=B=2\) give
\((X-Y/2)(X+Y/2)\) with trivial arithmetic group. For the reverse
shape \((2,0)\), \(c=3/4\), and the same exponents give an
irreducible quadratic over \(\mathbb Q(Y)\) that splits over
\(\mathbb Q(\sqrt3)(Y)\). This explains the separate degree-one
boundary.

## Sources and checks

The recurrence is [DLMF 18.22.2–3](https://dlmf.nist.gov/18.22#i).
The [native endpoint theorem](hahn-fixed-endpoint-complete-groups.html)
supplies its own Jacobi and finite-field proofs. The second grid
argument above uses only identities (3)–(5). For an additional check,
the repository verifier named `arithmetic_endpoint_hahn_verify.py`
replays the corresponding endpoint calculation and the two exceptional
low-degree discriminants.
