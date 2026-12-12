# Hahn polynomials with arbitrary real shapes in the orthogonality range

## A classification with the cutoff as a variable {#hahn-fixed-shape-irreducibility-theorem}

Fix real \(\alpha,\beta>-1\) and put \(S=\alpha+\beta\). For each
integer \(n\ge1\) write
\[
H_n(x,N)=\frac{(\alpha+1)_n(-N)_n}{(n+S+1)_n}
{}_3F_2\!\left(\begin{matrix}-n,n+S+1,-x\\\alpha+1,-N\end{matrix};1\right).
\tag{1}
\]
Here \((a)_j\) is the rising factorial. The product
\((-N)_n/(-N)_j=(-N+j)_{n-j}\) is canceled before evaluation. Thus
\(H_n\) is monic of degree \(n\) in \(x\) and has total degree \(n\)
in \(x,N\).

**Theorem.** For every such pair of shapes the following is the full
factorization in \(\mathbb C[x,N]\).

* For \(\alpha\ne\beta\) the polynomial \(H_n\) is irreducible.
* For \(\alpha=\beta=r\), write \(n=2m+\epsilon\),
  \(\epsilon\in\{0,1\}\). Then
  \[
  H_n(x,N)=(x-N/2)^\epsilon R_{n,r}(x-N/2,N).
  \]
  The residual \(R_{n,r}\) is absolutely irreducible when \(m\ge1\).
  For \(n=1\) it equals \(1\).

For \(n\ge2\), let \(F\) denote \(H_n\) in the unequal case and
\(R_{n,r}\) in the equal case. For all \(a,b\ge1\) integral,
\(A\in\mathbb C^\times\) and \(B\in\mathbb C\), the polynomial
\[
F(AX^a+B,n-1+Y^b)
\tag{2}
\]
is irreducible in \(\mathbb C[X,Y]\). Every dominant monomial map of
the two coordinates \(U,V\) in \(F(AU+B,n-1+V)\) also preserves
irreducibility in the Laurent polynomial ring.

The shapes here are fixed, and \(N\) is transcendental. See the
[generic composition theorem](hahn-rational-composition-groups.html)
for the problem with independent shape parameters. In the symmetric
case the [centered branch argument](iliev-xu-hahn-irreducibility.html#centered-theorem)
proves the theorem, including the additional range \(r<1/2-n\).
For unequal shapes we give the proof below. The case \(S<0\) needs
a separate estimate because the diagonal in the Hahn recurrence
decreases after its first step.

## The monic recurrence

Reflection gives
\[
H_n^{(\alpha,\beta)}(x,N)=
(-1)^n H_n^{(\beta,\alpha)}(N-x,N).
\]
This follows by reversing the Hahn weights at integers \(N\ge n\)
and then by polynomial identity. To establish irreducibility of (1)
we may therefore assume \(\alpha<\beta\). Write \(D=\alpha-\beta\).
We first suppose \(n\ge2\).

By [DLMF 18.20.5](https://dlmf.nist.gov/18.20.E5) and
[18.22.2–3](https://dlmf.nist.gov/18.22#i), the monic recurrence is
\[
H_{j+1}=(x-b_j)H_j-\gamma_jH_{j-1},\qquad
H_0=1,\quad H_1=x-b_0 .
\]
After canceling removable factors at the first indices, its
coefficients are
\[
\begin{aligned}
b_0&=\frac{N(\alpha+1)}{S+2},\\
b_j&=\frac N2-\frac D4+
\frac{DS(2N+S+2)}{4(S+2j)(S+2j+2)}
\quad(j\ge1),\\
\gamma_1&=\frac{N(\alpha+1)(\beta+1)(N+S+2)}
 {(S+2)^2(S+3)},\\
\gamma_j&=\frac{j(N-j+1)(S+j)(\alpha+j)(\beta+j)(S+N+j+1)}
 {(S+2j-1)(S+2j)^2(S+2j+1)}
 \quad(j\ge2).
\end{aligned}
\tag{3}
\]
These identities hold also at \(S=0,-1\) by continuity. The monic
polynomial is the characteristic polynomial of a tridiagonal matrix
with diagonal \(b_j\), superdiagonal \(1\) and subdiagonal \(\gamma_j\).

For nonintegral \(0<N<n-1\) the products \(\gamma_j\) have the signs
of \(N-j+1\), hence are positive up to \(q=\lceil N\rceil\) and
negative thereafter. We need a simple smallest real root for each
such \(N\). We will also use \(b_j>b_0\) for \(j\ge1\) at every real
\(N\in[0,n-1]\).

## Nonnegative shape sum

For \(S>0\) subtraction in (3) gives
\[
b_{j+1}-b_j=
-\frac{DS(2N+S+2)}
{(S+2j)(S+2j+2)(S+2j+4)}>0
\quad(0\le j\le n-2).
\]
For \(S=0\) we have \(b_j=N/2-D/4\) for \(j\ge1\), while
\(b_1-b_0=-D(N+1)/4>0\). Thus the
[monotone diagonal lemma](iliev-xu-hahn-irreducibility.html#pivot-lemma)
applies in both cases.

## Negative shape sum {#negative-sum}

Suppose \(-2<S<0\). Put
\[
\delta=-S,\qquad
\lambda=\frac{\beta-\alpha}{S+2}\in(0,1),\qquad
E=\frac{\lambda(2N+S+2)}4 .
\]
Here \(E>0\) since \(S>-2\). The diagonal differences
\(d_j=b_j-b_0\) satisfy
\[
d_j=E\left(1+
 \frac{\delta(2-\delta)}{(2j-\delta)(2j+2-\delta)}
 \right),\qquad
 E\le d_j\le d_1=\frac{4E}{4-\delta}<2E
\tag{4}
\]
for every \(j\ge1\). We use these bounds in place of monotonicity.

For nonintegral \(0<N<n-1\), take the backward pivots
\[
u_j=t+d_j,\quad p_{n-1}=u_{n-1},\quad
p_j=u_j-\frac{\gamma_{j+1}}{p_{j+1}} .
\]
The first part of the [pivot proof](iliev-xu-hahn-irreducibility.html#pivot-lemma)
uses only \(d_j>0\) for \(j\ge1\) and the signs of \(\gamma_j\).
It gives \(\tau>0\) such that at \(t=\tau\) we have \(p_0=0\) and
\(p_j>0\) for \(j\ge1\), while all pivots are positive for \(t>\tau\).
We prove \(p'_0(\tau)>0\).

Write \(W=t+E\). For \(j\ge q\) the estimates
\[
-p_j< Wp'_j\le p_j
\tag{5}
\]
follow by backward induction, since \(W\le u_j\) and at a step
\(p=u+a/v\), \(a>0\), the derivative satisfies
\(W-a/v\le Wp'\le W+a/v\). In what follows all quantities are
evaluated at \(t=\tau\).

At the first subtraction put \(p=p_{q-1}\). If
\(p\ge d_{q-1}-E\), (5) gives
\[
p'=1+\frac{\gamma_qp'_q}{p_q^2}>
1-\frac{\gamma_q}{Wp_q}
=1-\frac{u_{q-1}-p}{W}\ge0.
\tag{6}
\]
This always covers \(q=1\) because \(d_0=0\).

It remains to treat \(q\ge2\) and \(p<d_{q-1}-E\). In this case
\(p_q<\gamma_q/W\). We compare \(\gamma_q\) with \(W^2\).
First, \(p_0=0\) gives \(t p_1=\gamma_1\), and \(p_1<u_1\).
Using (4) and
\((\alpha+1)(\beta+1)=(S+2)^2(1-\lambda^2)/4\), we find
\[
\begin{aligned}
W^2&\ge \gamma_1+E^2\\
&=\frac{N(N+S+2)(1-\lambda^2)}{4(S+3)}
  +\frac{\lambda^2(2N+S+2)^2}{16}\\
&>N^2\left(\frac{1-\lambda^2}{12}
           +\frac{\lambda^2}{4}\right)
\ge\frac{N^2}{12}.
\end{aligned}
\tag{7}
\]
On the other hand,
\[
(\alpha+q)(\beta+q)\le\frac{(2q-\delta)^2}{4},\qquad
3q(q-\delta)\le(2q-\delta)^2-1 .
\]
For the second inequality the difference is
\((q-\delta/2)^2+3\delta^2/4-1>0\). Substitution in (3) gives
\[
\gamma_q
\le\frac{(N+1)^2-q^2}{12}
\le\frac{(N+1)^2-4}{12}
<\frac{N^2}{6}<2W^2 .
\tag{8}
\]
Thus \(p_q<2W\). If \(q=n-1\), then \(p'_q=1\).
Otherwise (5) applied to \(p_{q+1}\) gives
\[
p'_q\ge1-\frac{p_q-u_q}{W}
       \ge2-\frac{p_q}{W}>0.
\]
It follows that \(p'_{q-1}=1+\gamma_qp'_q/p_q^2>0\) in this
case too. Each earlier subtraction has positive derivative. In
particular \(p'_0(\tau)>0\). The product of the pivots therefore has a
simple zero at \(\tau\), and \(b_0-\tau\) is the simple smallest real
root. This completes the negative-sum case.

## From the integer fibers to absolute irreducibility

At \(N=M\in\{0,\ldots,n-1\}\), cancellation in (1) gives
\(H_{M+1}(x,M)=\prod_{i=0}^M(x-i)\). If \(M<n-1\) the zero
\(\gamma_{M+1}(M)=0\) separates this grid from a remaining block.
Its adjacent products are negative and its diagonal entries are
strictly larger than \(b_0=M(\alpha+1)/(S+2)\ge0\). After a diagonal
similarity its off-diagonal part is skew-symmetric. The real part of
every eigenvalue is therefore strictly positive, by evaluating the
Hermitian part on an eigenvector. Thus zero is the simple smallest
real root at each integer cutoff.

As in the [branch continuation argument](iliev-xu-hahn-irreducibility.html#unequal-shapes),
the implicit function theorem and boundedness of roots on compact
cutoff intervals give a single connected simple branch through all
\(n\) points \((0,M)\). Moreover
\[
H_n(0,N)=\frac{(\alpha+1)_n}{(n+S+1)_n}(-N)_n
\]
is a nonzero polynomial. The [line-intersection criterion](iliev-xu-hahn-irreducibility.html#line-criterion)
proves absolute irreducibility. Reflection now handles the opposite
ordering.

## Powers and degree one

For either ordering the monic limiting polynomial
\[
\left.t^nH_n(Z/t,1/t)\right|_{t=0}
=\frac{(-1)^nn!}{(n+S+1)_n} P_n^{(\alpha,\beta)}(1-2Z)
\]
has simple roots in \((0,1)\) by [Jacobi orthogonality](https://dlmf.nist.gov/18.2#vi).
Thus a root of \(H_n\) has a simple pole at infinity. At \(N=n-1\)
there are \(n\ge2\) simple grid roots, at least one different from
\(B\). These are exactly the two hypotheses of the
[power transfer](iliev-xu-hahn-irreducibility.html#power-transfer).
First use reciprocal Eisenstein at infinity for \(AX^a+B\), then
Eisenstein at a nonzero preimage of the grid for \(Y^b=N-n+1\).
The adjugate argument there gives every dominant monomial substitution.

For \(n=1\) the monic polynomial is \(x-cN\) with
\(c=(\alpha+1)/(S+2)\). The polynomial \(AX^a+B-cY^b\) is
irreducible over \(\mathbb C\) for \(B\ne0\), by Eisenstein at a
simple zero of \(cY^b-B\). For \(B=0\) it has exactly
\(\gcd(a,b)\) irreducible binomial factors over \(\mathbb C\).

## What is known about the groups

For the unshifted input \(AX^d\) a constant rescaling over
\(\mathbb C\) reduces to \(X^d\). The
[second grid argument](hahn-endpoint-cutoff-powers.html#second-grid)
determines the full radical kernel for every unequal pair in this
theorem, even after the displaced cutoff power. The analogous
[folded argument](centered-hahn-full-groups.html#radical-kernel)
applies in the symmetric case. The permutation group on the original
roots or root pairs still requires a separate argument. Exact
determinations include [eighteen ordered endpoint shapes](hahn-endpoint-cutoff-powers.html)
and [fifteen symmetric shapes](centered-hahn-full-groups.html).

## A finite exceptional set for the input shift {#unequal-shifts}

In the unequal case one can also give an explicit sufficient test on
the shift \(B\) for each \(n\ge2\). Write \(\Delta(N)=\operatorname{disc}_x
H_n(x,N)\), and exclude the zeros of
\[
 \operatorname{disc}_N H_n(B,N)\,
 \operatorname{Res}_N\bigl(H_n(B,N),(N-n+1)\Delta(N)\bigr).
\]
This is a nonzero polynomial in \(B\). Indeed (1) gives a nonzero
constant leading coefficient in \(N\), and irreducibility in the two
variables implies separability in \(N\) over \(\mathbb C(B)\).
At each zero of \((N-n+1)\Delta(N)\), evaluation gives a monic
polynomial of degree \(n\) in \(B\).

For any remaining \(B\) and any \(b\ge1\), choose a root \(N_0\) of
\(H_n(B,N)\) and a preimage \(Y_0\) under \(N=n-1+Y^b\). The map
is unramified there. All \(n\) roots in \(x\) lift as distinct power
series in \(Y-Y_0\), and exactly one of their differences from \(B\)
has valuation one. The other differences are units. Taking \(a\)-th
roots of these differences divided by \(A\) gives a full cyclic
rotation on a single block by local inertia. By transitivity all
blocks admit independent rotations. Thus over \(\mathbb C(Y)\) the
group of (2) is \(C_a^n\rtimes G_b\), with \(G_b\) the group on the
original \(n\) roots after the cutoff substitution. This condition
is sufficient. It need not identify the minimal exceptional set.

A restriction really is necessary. For \((\alpha,\beta)=(0,1)\),
\[
 H_2(x,N)=x^2-\frac{4N+1}{5}x+\frac{N(N-1)}{10}.
\]
The discriminant in \(N\) of \(10H_2(B,N)\) is \(24B^2+24B+1\).
At \(B=(-6\pm\sqrt{30})/12\), the product of the two shifted roots
is a square in \(\mathbb C(N)\). For \(a=2\) an independent flip of
one square root is then impossible. The irreducibility statement in
(2) still holds.
