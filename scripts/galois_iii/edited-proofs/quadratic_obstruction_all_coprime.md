## Theorem

Let \(n>8\), \(0<k<n\), \(\gcd(n,k)=1\), and suppose
\[
 f(X)=X^n+aX^k-1
\]
is irreducible over \(\mathbb Q\). If \(|a|=4\), its root field does not
contain \(\mathbb Q(\sqrt2)\). If \(|a|=5\), its root field does not contain
\(\mathbb Q(\sqrt5)\).

This excludes the entire real-quadratic obstruction singled out in
Garmi, arXiv:2610.22764v3, Remark 4.2, in coprime exponent directions.
The assertion assumes irreducibility over \(\mathbb Q\); it does not
settle the separate general irreducibility conjecture for these trinomials.

## 1. Normalization and the positive coefficient budget

Odd \(n\) excludes quadratic subfields by degree. Assume \(n=2m\) is even;
then \(k\) is odd. Reciprocating and multiplying by \(-1\) replaces
\((a,k)\) by \((-a,n-k)\), while \(X\mapsto-X\) changes \(a\) to \(-a\).
We may therefore assume \(0<k<m\) and \(a=A>0\).
Equality \(k=m\) is impossible when \(n>2\) and \(\gcd(n,k)=1\).

Let \(F\) be the indicated real quadratic field. If \(F\) embeds in a root
field, then \(f=g\bar g\) for a monic polynomial
\(g\in\mathcal O_F[X]\) of degree \(m\). Define
\[
 H(X)=g(X)X^m\bar g(1/X).
\]
Writing \(H^*(X)=X^nH(1/X)\), we have
\(\bar H=H^*\) and \(HH^*=ff^*\). If
\(H=\sum_{j=0}^n h_jX^j\) and \(c=h_0\), then
\[
 h_{n-j}=\bar h_j,\qquad c\bar c=-1,\qquad
 \sum_{j=0}^n h_j^2=A^2+2.                         \tag{1}
\]
The coefficients are real in either embedding of \(F\), so every term in
the final sum is nonnegative. Replacing \(H\) by \(H^*,-H\), or \(-H^*\)
preserves these identities. Since \(c\bar c=-1\) and \(c\notin\mathbb Q\),
exactly one endpoint has absolute value greater than one. We can
consequently normalize \(c<-1\). Then \(\operatorname{Tr}(c)<0\), and
\[
 \operatorname{Tr}(c)^2+2=c^2+\bar c^2\le A^2+2.
\]
The elementary norm equations give the following possibilities.

| \(A\) | \(F\) | Possible \(c\) | Budget after the endpoints |
|---:|---|---|---:|
| \(4\) | \(\mathbb Q(\sqrt2)\) | \(-1-\sqrt2\) | \(12\) |
| \(5\) | \(\mathbb Q(\sqrt5)\) | \(-\phi\) | \(24\) |
| \(5\) | \(\mathbb Q(\sqrt5)\) | \(-\phi^3=-2-\sqrt5\) | \(9\) |

Here \(\phi=(1+\sqrt5)/2\). For \(A=4\), write \(c=u+v\sqrt2\) and use
\(-4\le2u<0\) and \(u^2-2v^2=-1\). For \(A=5\), write
\(c=(u+v\sqrt5)/2\) and use \(-5\le u<0\) and \(u^2-5v^2=-4\).
These finite equations yield exactly the displayed possibilities.
No root-location hypothesis has been used.

For \(z\in\mathcal O_F\), define
\[
 \operatorname{cost}(z)=z^2+\bar z^2,\qquad
 T(z)=\operatorname{Tr}(\bar c z).
\]
The required integer-lattice calculations are:

| \(c\) | Coordinates for \(z\) | \(\operatorname{cost}(z)\) | \(T(z)\) | Minimum nonzero cost with \(T(z)=0\) |
|---|---|---|---|---:|
| \(-1-\sqrt2\) | \(u+v\sqrt2\) | \(2u^2+4v^2\) | \(-2u+4v\) | \(12\) |
| \(-\phi\) | \((u+v\sqrt5)/2,\ u\equiv v\pmod2\) | \((u^2+5v^2)/2\) | \((-u+5v)/2\) | \(15\) |
| \(-\phi^3\) | the same coordinates | \((u^2+5v^2)/2\) | \(-2u+5v\) | \(90\) |

For \(T(z)=4\) in the first row, the minimum cost is \(4\). For
\(T(z)=5\) in the second row, it is \(10\). For \(T(z)=5\) in the
third row, it is \(15\).

## 2. The first nonzero coefficient below the midpoint

Below degree \(m\), the only nonconstant nonzero coefficient of \(ff^*\)
is its coefficient \(A\) at degree \(k\). Let \(j\le k\) be the first
nonzero coefficient \(h_j\) of \(H\). Such an index must exist because
\([X^k](HH^*)=A\). If \(j<k\), then \(T(h_j)=0\).

For \(A=4\), the minimum trace-zero cost \(12\) consumes the whole budget.
All other paired coefficients and the middle coefficient then vanish.
The only possible nonzero coefficient of \(HH^*\) below degree \(m\),
apart from the vanishing trace at \(j\), would occur at \(2j\).
It cannot supply degree \(k\), since \(2j\) is even and \(k\) is odd.
This is a contradiction.

For \(A=5,c=-\phi^3\), a nonzero trace-zero coefficient costs \(90>9\),
so \(j<k\) is impossible. The coefficient at \(k\) would then have
\(T(h_k)=5\), whose minimum cost \(15\) also exceeds the entire budget
\(9\). This endpoint case is impossible.

For \(A=5,c=-\phi\), a first trace-zero coefficient costs \(15\) and
has norm \(5\); the remaining budget is \(9\). Before
\(\min(2j,k)\), every other nonzero coefficient would again have trace
zero and cost at least \(15\), so there are none. If \(2j<k\), the
coefficient at \(2j\) requires \(T(h_{2j})=-5\). If \(k<2j\), the
coefficient at \(k\) requires \(T(h_k)=5\). Both require cost at least
\(10\), exceeding \(9\). Equality \(2j=k\) is impossible by parity.

Consequently, in every remaining case the first nonzero low coefficient
is exactly \(h_k\). Its cost leaves at most \(8\) for \(A=4\), and at most
\(14\) for \(A=5\). These budgets are strictly smaller than the cost of
any nonzero trace-zero coefficient.

## 3. Every direction \(k>1\) is impossible

Induct on \(j<m\). Suppose all earlier nonzero coefficients have indices
divisible by \(k\). At an index \(j\) not divisible by \(k\), the
coefficient of \(ff^*\) is zero and all interior convolution terms in
\([X^j](H\bar H)\) vanish. Hence \(T(h_j)=0\). The remaining budget is
too small for a nonzero coefficient with this trace. Thus
\[
 h_j=0\quad\text{if }0<j<m\text{ and }k\nmid j.      \tag{2}
\]

Assume \(k>1\). Since \(\gcd(m,k)=1\), we have \(k\nmid m\).
The middle coefficient \(h_m\) is rational, hence an integer.
Its coefficient equation in \(H\bar H\) becomes
\(h_m\operatorname{Tr}(c)=0\): all other summands have indices divisible
by \(k\), whereas \(m\) is not divisible by \(k\), and
\([X^m](ff^*)=0\). Therefore \(h_m=0\).

Define
\[
 V(Z)=\sum_{jk<m}h_{jk}Z^j.
\]
Equation (2) and conjugate reversal give
\[
 H(X)=V(X^k)+X^n\bar V(X^{-k}).
\]
Let \(q=\deg V\). Then \(q\ge1\) and \(2qk<n\). In \(H\bar H\), every
coefficient of degree \(rk<n\) divisible by \(k\) comes only from
\(V(X^k)\bar V(X^k)\). Indeed, the cross terms have degrees
\(n+(i-j)k\), which are not divisible by \(k\), while the product of the
two high parts has every degree greater than \(n\).

Among the terms of \(ff^*\) below degree \(n\), the only degrees divisible
by \(k\) are \(0\) and \(k\), with coefficients \(-1\) and \(A\).
Consequently
\[
 V(Z)\bar V(Z)=-1+AZ.
\]
The left side has degree \(2q\ge2\), whereas the right side has degree
one. This contradiction proves the theorem for every \(k>1\).

## 4. The remaining direction \(k=1\)

Here \(n>8\). The first four coefficient equations and the same budget
are exactly those proved in [Sections 5.1–5.2 of the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#negative-constants-a-quadratic-coefficient-argument). They give a contradiction in both quadratic
fields. That proof uses only identity (1) of this note, the endpoint list, and the first five
coefficients \(-1,A,0,0,0\) of \(ff^*\). It applies verbatim and completes
the theorem.

## 5. The local bound in arbitrary coprime directions

The [local estimate in the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#local-bounds-and-the-block-quotient) also extends to every \(k\).
Consider
\[
 f=X^n+aX^k+b,\qquad b=\pm1,\qquad \gcd(n,k)=1.
\]
For \(p\mid a\), put \(t=v_p(a)\). All roots are \(p\)-adic units.
If \(p\nmid n\), the derivative is a unit. If \(p\mid n\), then
\(p\nmid k\); unless \(v_p(n)=t\), every derivative valuation is at most
\(t\). In the remaining case write \(n=p^t n_0\), \(a=p^t a_0\).
A derivative cancellation requires simultaneously
\[
 \bar\alpha^k=\frac{n_0b}{ka_0},
 \qquad \bar\alpha^{\,n_0}=-b
 \quad\text{in characteristic }p.
\]
Since \(\gcd(k,n_0)=1\), there is at most one such residue, and it lies
in \(\mathbb F_p\). Its multiplicity in the reduction of \(f\) is \(p^t\).
The Hensel factor has degree \(p^t\), so the same local different bound
as before gives
\[
 v_p(\operatorname{Disc}L)\le nt+p^t-1,
\]
where \(L\) is the root field.

Away from \(a\), a repeated root can occur only if \(n,k,n-k\) are all
units modulo the residue characteristic. The two monomial equations
then give at most one root, by \(\gcd(n,k)=1\), and
\[
 \alpha^2 f''(\alpha)=k(k-n)a\alpha^k\ne0.
\]
Thus inertia away from \(a\) is trivial or a transposition. At \(2\),
one of \(n,k,n-k\) is even, so the reduction is squarefree.

Combining this bound, the [independently sourced small-field lemma](perron-small-discriminant-fields.html#perron-small-discriminant-fields-theorem), the
[positive-constant exclusions in the fixed-coefficient Perron note](perron-coefficients-three-four-five.html#positive-constants), and the theorem above
shows that **every irreducible** trinomial
\[
 X^n+aX^k+b,\qquad
 \gcd(n,k)=1,\quad |a|\in\{3,4,5\},\quad b=\pm1,
\]
has group \(S_n\) when \(n>50\). This statement retains its explicit
irreducibility hypothesis. The Perron theorem for \(k=1\) has no such
unresolved hypothesis and already treats every degree.
