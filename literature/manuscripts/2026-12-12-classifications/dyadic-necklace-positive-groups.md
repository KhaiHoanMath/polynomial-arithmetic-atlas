# Positive dyadic necklace levels with nonsquare discriminant

<span id="dyadic-necklace-positive-groups-theorem"></span>

The [integral-level algorithm](dyadic-necklace-integer-groups.html) determines the arithmetic action at every level. For an irreducible real seed with roots of opposite signs we can replace the field calculations by quadratic characters. Let
\[
 c>0,\qquad D=1+4c\text{ nonsquare},\qquad d\ge1,
 \quad f_{c,d}(X)=X^{2d}-X^d-c.
\]
Thus the quadratic seed is irreducible; the remaining positive levels are
exactly \(c=t(t+1)\), already covered by the complete algorithm.
Put
\[
 \alpha=(1+\sqrt D)/2>0,\quad\beta=(1-\sqrt D)/2<0,
 \quad K=\mathbb Q(\sqrt D),\quad q=\alpha\beta=-c.
\]

## 1. A diagonal-relation theorem

**Theorem 1.** In every cyclotomic compositum \(E=K(\zeta_M)\) with \(d\mid M\),
\[
 \alpha^a\beta^b\in E^{*d}
 \quad\Longrightarrow\quad a\equiv b\pmod d.
 \tag{1}
\]
Consequently the only relations modulo \(d\) are
\[
 R_d(E)=\{(t,t):(-c)^t\in E^{*d}\}.
 \tag{2}
\]

The elementary observation driving the proof is that a real number in
\(\mathbb Q^{\mathrm{ab}}\) has only real conjugates: its field is a real
Galois extension of \(\mathbb Q\). In particular its square is nonnegative
under every embedding.

First, \(K\) is independent of every positive rational radical supported on
primes dividing \(c\) that belongs to \(\mathbb Q^{\mathrm{ab}}\). More
precisely, if \(r>0\), \(r^h=c^j\), and \(r\in\mathbb Q^{\mathrm{ab}}\),
then \(r^2\in\mathbb Q\). Indeed its real normal field has conjugates
among \(r\mu_h\), hence only \(r,-r\). The square class of \(r^2\)
is supported on primes dividing \(c\), whereas the nontrivial square class
of \(D\) is odd and coprime to \(c\). Thus \(K\cap\mathbb Q(r)=\mathbb Q\).
There is an automorphism of their compositum interchanging \(\alpha,\beta\)
and fixing \(r\).

We claim that \(R=\alpha/\beta\) is not an odd-prime power in
\(\mathbb Q^{\mathrm{ab}}\). For an odd prime \(p\), first suppose it is
one in \(K\). The ideals of \(\alpha,\beta\) are coprime, because their
sum is one. Every rational prime dividing \(c\) is unramified and split in
\(K\), since \(\gcd(c,D)=1\) and the two reductions 0 and 1 are distinct.
The two conjugate prime valuations of \(R\) are therefore
\(v_\ell(c),-v_\ell(c)\). They force \(p\mid v_\ell(c)\) for every
\(\ell\), so \(-c\in\mathbb Q^{*p}\). Since
\(R=\alpha^2/(-c)\), Bézout with \((2,p)=1\) gives \(\alpha\in K^{*p}\).
For \(c=1\), the same conclusion follows directly because \(-1\) is an
odd-prime power.

But \(\alpha=\gamma^p\) is impossible. The element \(\gamma\) is integral,
its trace \(s\) and norm \(v\) are integers, and \(v^p=-c\), so \(v<0\).
The odd power trace \(S_p(s,v)\) is divisible by \(s\); since it equals one,
\(s=1\) or \(-1\). The recurrence
\(S_0=2,S_1=s,S_j=sS_{j-1}-vS_{j-2}\) shows
\(S_p(1,v)>1\) and \(S_p(-1,v)<0\), both contradictions.

A non-\(p\)-th-power in \(K\) cannot become one in an abelian extension
when \(p\) is odd and \(\mu_p\not\subset K\). Otherwise the irreducible
binomial \(X^p-R\) would have a root in a normal extension of degree \(p\),
forcing \(\zeta_p\) into that extension. Its degree over \(K\) divides
both \(p\) and \(p-1\), impossible because \(K\) is real. This proves
the claim over \(\mathbb Q^{\mathrm{ab}}\).

Next, \(R\) is not a fourth power in \(\mathbb Q^{\mathrm{ab}}\). If
\(z^4=R\), then \(z^2=\eta\alpha/\sqrt c\), with \(\eta=i\) or \(-i\).
Divide \(z\) by a square root of \(\eta\), which is a root of unity.
The resulting element \(y\in\mathbb Q^{\mathrm{ab}}\) satisfies
\(y^2=\alpha/\sqrt c>0\), so \(y\) is real. The field \(K\) is independent
of \(\mathbb Q(\sqrt c)\), by \(\gcd(c,D)=1\). The automorphism interchanging
\(\alpha,\beta\) and fixing \(\sqrt c\) would send this square to the
negative number \(\beta/\sqrt c\), a contradiction.

Now apply the nontrivial automorphism of \(K\) to a proposed relation in
(1), using any lift to the abelian field \(E\), and divide. This gives
\(R^{a-b}\in E^{*d}\). If \(g=\gcd(a-b,d)\), roots of unity and Bézout
show that \(R\) is a \((d/g)\)-th power in \(E\). Explicitly, after taking
a \(g\)-th root of the equality, the possible factor in \(\mu_g\) can be
absorbed using \(\mu_d\subset E\); then use
\(\gcd((a-b)/g,d/g)=1\). The preceding two obstructions leave only
\(d/g=1\) or 2.

Suppose the second possibility holds. Then \(d\) is even and, after removing
a \(d\)-th power of \(\alpha\), the relation has the form
\[
 z^d=\alpha^{d/2}(-c)^b.
\]
Put \(h=d/2\). The element \(r=z^2/\alpha\) satisfies \(r^h=(-c)^b\).
Write \(r=\eta r_0\), where \(\eta\) is a root of unity and
\(r_0=c^{b/h}>0\). Then \(r_0\in\mathbb Q^{\mathrm{ab}}\), and the opening
observation gives \(r_0^2\in\mathbb Q\) and
\(K\cap\mathbb Q(r_0)=\mathbb Q\). Dividing \(z\) by a square root of
\(\eta\) produces a real element \(y\in\mathbb Q^{\mathrm{ab}}\) with
\(y^2=\alpha r_0>0\). Conjugating \(K\) alone sends it to
\(\beta r_0<0\), the final contradiction. Thus \(d/g=1\), proving (1)
and (2). No assumption about a generic level has been made. \(\square\)

## 2. Explicit finite congruences for the full group

For \(c>1\), put
\[
 H=\gcd_{p\mid c}v_p(c),\qquad g=\gcd(d,H),\qquad
 e=d/g,\qquad A=c^{1/g}.
\]
For \(c=1\), use the convention \(g=d,e=1,A=1\).
Then \(\gcd(e,h(A))=1\) when \(A>1\), where \(h(A)=\gcd_{p\mid A}v_p(A)\). Put \(M=2d\), and let \(D_0\)
be the positive fundamental discriminant of \(K\). If \(e\) is even,
\(A\) is nonsquare; let \(D_A\) be the fundamental discriminant of
\(\mathbb Q(\sqrt A)\). Define
\[
 \varepsilon=\begin{cases}2,&2\mid e\text{ and }D_A\mid M,\\
                           1,&\text{otherwise},\end{cases}
 \qquad j=\begin{cases}2,&D_0\mid d,\\1,&D_0\nmid d.\end{cases}
\]
Take all tuples
\[
 (s_0,s_1,\delta,t,u)\in
 (\mathbb Z/d)^2\times\{0,1\}\times\mathbb Z/e
                      \times(\mathbb Z/2d)^\times
\]
that satisfy
\[
\begin{aligned}
 s_0+s_1&\equiv gt+(u-1)/2\pmod d,\\
 (-1)^t&=\chi_{D_A}(u)&&\text{if }\varepsilon=2,\\
 (-1)^\delta&=\chi_{D_0}(u)&&\text{if }j=2.
\end{aligned}                                             \tag{3}
\]
The integer \((u-1)/2\) is well defined modulo \(d\), since \(u\) is odd
modulo \(2d\).

**Theorem 2.** The exact Galois group of \(f_{c,d}\) is the image of these
tuples under
\[
 (i,k)\longmapsto(i+\delta,uk+s_i),
 \qquad i\in\{0,1\},\quad k\in\mathbb Z/d.                 \tag{4}
\]
Its order is
\[
 \boxed{\frac{2de\varphi(2d)}{\varepsilon j\kappa}},          \tag{5}
\]
where \(\kappa=2\) exactly when \(e\) is even and either \(\varepsilon=1\)
or
\[
 (-1)^{e/2}=\chi_{D_A}(1+d);
\]
otherwise \(\kappa=1\). These are elementary integer arithmetic and
quadratic-character tests; there is no remaining root-extraction test.

**Proof.** Set \(C_M=\mathbb Q(\zeta_M)\), \(\theta=A^{1/e}>0\), and
\(B'=C_M(\theta)\). Its group consists precisely of the pairs \((t,u)\)
with the second constraint in (3), acting by
\(\theta\mapsto\zeta_e^t\theta\), \(\zeta_M\mapsto\zeta_M^u\).
Indeed the only proper positive rational radical of \(A\) that can lie in
an abelian extension has degree two: its real root field must be normal,
and all its real conjugates are among the two possibilities \(\theta,-\theta\).
The condition \(\gcd(e,h(A))=1\) gives \([\mathbb Q(A^{1/s}):\mathbb Q]=s\) for \(s\mid e\). Indeed, taking norms of the \(s\)-th power implies \(s\mid v_p(A)[\mathbb Q(A^{1/s}):\mathbb Q]\) for every \(p\), and the reverse bound is immediate. When \(A=1\) we have \(e=1\). Thus \([B':C_M]=e/\varepsilon\), and compatibility with
\(\theta^{e/2}=\sqrt A\) is precisely the displayed quadratic character.
The same argument shows that the maximal abelian subfield of \(B'\) is
\(C_M\) if \(e\) is odd, and \(C_M(\sqrt A)\) otherwise.

Because \(\gcd(D,A)=1\), the conductor of the quadratic field
\(\mathbb Q(\sqrt{DA})\) is divisible by \(D_0\). It follows that
\(K\subset C_M(\sqrt A)\) only if \(K\subset C_M\). Consequently
\([K\cap B':\mathbb Q]=j\), with character \(\chi_{D_0}(u)\) when
\(j=2\). This proves the third constraint in (3) and
\([KB':\mathbb Q]=2e\varphi(2d)/(\varepsilon j)\).

Choose \(x_0^d=\alpha,x_1^d=\beta\) with
\(x_0x_1=\rho=\zeta_{2d}\theta\), which has \(\rho^d=-c\).
Theorem 1 and Kummer duality show that the splitting field after adjoining
\(C_M\) has relative group \(C_d\) over \(KB'\), acting by opposite
phases on \(x_0,x_1\). The product relation gives the first congruence
in (3). Counting its \(d\) phase solutions over each compatible base
automorphism proves that every tuple occurs.

The kernel of the action (4) requires \(\delta=0\), \(s_0=s_1=0\), and
\(u\equiv1\pmod d\). It is trivial for odd \(d\). For even \(d\), its
only possible nonidentity element has \(u=1+d\). The first constraint in
(3) then forces \(e\) even and \(t=e/2\). The \(D_0\) constraint is
automatic, since \(D_0\mid d\) whenever it occurs. The \(D_A\) constraint
is exactly the condition defining \(\kappa\). Dividing the tuple count by
this kernel proves (5). \(\square\)

The formulas include, for example, the orders 32 at \((c,d)=(1,4)\), 20 at
\((1,5)\), 80 at \((1,10)\), and 72 at \((3,6)\). The complete dyadic
algorithm independently yields the same answers. Negative levels and positive levels of the form \(t(t+1)\) retain the full bounded-degree classification of the main
chapter; no statement about those levels is inferred from the total-reality
argument.


For the duality used after adjoining the roots of unity, see [Lenstra, Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf). The comparison with the relation-lattice calculation is a check on the formula in examples. The proof of Theorems 1 and 2 is uniform.
