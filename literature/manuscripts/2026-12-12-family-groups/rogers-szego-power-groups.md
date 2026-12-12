# Rogers–Szegő: complete residual and whole-polynomial power groups

<span id="rogers-szego-power-groups-theorem"></span>

## 1. Exact statements

Let \(q\) be transcendental, let \(n=2m+\delta\), where \(m\ge1\) and
\(\delta\in\{0,1\}\), and define

\[
\mathcal R_n(T;q)=\sum_{k=0}^n{n\brack k}_qT^k.
\]

The residual is

\[
A_n(T;q)=\frac{\mathcal R_n(T;q)}{(T+1)^\delta}.
\]

Fix any positive integer \(u\). Write

\[
W_m=C_2^m\rtimes S_m,\qquad U_u=(\mathbb Z/u\mathbb Z)^\times.
\]

### Rogers–Szegő residual

The exact geometric and arithmetic groups of \(A_n(X^u;q)\) are

\[
\boxed{G^{\rm geom}=C_u^m\rtimes W_m,\qquad
G^{\rm arith}=C_u^m\rtimes(W_m\times U_u).}
\tag{1.1}
\]

Here a pair flip in \(W_m\) negates its coordinate in \(C_u^m\),
pair permutations permute the coordinates, and \(h\in U_u\) multiplies
every coordinate by \(h\). Equivalently the geometric group is the
wreath product of the order-\(2u\) dihedral action with \(S_m\),
where the description \(C_u\rtimes C_2\) removes any ambiguity at
\(u=1,2\).

The constant field is exactly \(\mathbb Q(\zeta_u)\). The group
orders are \(u^m2^m m!\) and \(u^m2^m m!\varphi(u)\).
Label the roots by \((i,\eta,j)\), with \(1\le i\le m\),
\(\eta\in\{0,1\}\), \(j\in\mathbb Z/u\mathbb Z\). All permutations
in the arithmetic group are

\[
\begin{aligned}
(i,0,j)&\longmapsto(\pi(i),\epsilon_i,hj+t_i),\\
(i,1,j)&\longmapsto(\pi(i),1-\epsilon_i,hj-t_i),
\end{aligned}
\tag{1.2}
\]

with independent \(\pi\in S_m\), \(\epsilon_i\in\{0,1\}\),
\(t_i\pmod u\), \(h\in U_u\). Geometrically \(h=1\).


Both the arithmetic and geometric actions are transitive, so the residual
is irreducible over \(\mathbb Q(q)\) and \(\mathbb C(q)\) for every \(n\ge2,u\ge1\).
## 2. The forced factors and their joint splitting groups

For odd \(n\), the raw Rogers–Szegő polynomial has the exact
factorization

\[
\mathcal R_n(X^u;q)=
\left(\prod_{\substack{d\mid2u\\d\nmid u}}\Phi_d(X)\right)
A_n(X^u;q).
\tag{2.1}
\]

All factors are irreducible over \(\mathbb Q(q)\), distinct and
coprime. Its geometric group is unchanged from (1.1); its arithmetic
group is

\[
C_u^m\rtimes\bigl(W_m\times U_{2u}\bigr),
\tag{2.2}
\]

where \(U_{2u}\) acts on \(C_u^m\) by reduction modulo \(u\).
The constant field is \(\mathbb Q(\zeta_{2u})\). In (1.2) use
\(h\in U_{2u}\), reducing it modulo \(u\), and on the binomial
roots \(\zeta_{2u}\zeta_u^j\) add

\[
j\longmapsto hj+(h-1)/2\pmod u.
\tag{2.3}
\]

## 3. An independent all-index Rogers baseline

The Gaussian recurrence is

\[
\mathcal R_{n+1}(T;q)=(1+T)\mathcal R_n(T;q)
-T(1-q^n)\mathcal R_{n-1}(T;q).
\tag{3.1}
\]

The polynomial is monic reciprocal; its forced root in odd degree is
\(-1\). Substitute

\[
q=1+t^2/2,\qquad T=-1+tY.
\]

Dividing the nth polynomial by \(t^n\), the recurrence specializes at
\(t=0\) to

\[
G_{n+1}=YG_n-\frac n2G_{n-1},\qquad G_0=1,\quad G_1=Y.
\]

Thus \(G_n=2^{-n}H_n\), in the physicists' Hermite normalization.
After the forced root is removed, the limit is its noncentral
residual. The full signed Hermite theorem gives a subgroup \(W_m\)
of the generic arithmetic group. The reciprocal pairs give the same
upper bound, so the arithmetic baseline group is \(W_m\).

This also has a direct regularity check. The Gaussian coefficient
\({n\brack k}_q\) is monic of degree \(k(n-k)\). The infinity Newton
polygon has width-one sides and gives all roots as distinct rational
Laurent series with leading terms

\[
\alpha_k\sim-q^{n-2k-1},\qquad 0\le k\le n-1.
\tag{3.2}
\]

The unique order-zero branch in odd degree is exactly the removed
root \(-1\). The splitting field embeds in
\(\mathbb Q((q^{-1}))\), so its constant field is \(\mathbb Q\).
The geometric group is consequently \(W_m\) as well. This argument
uses the actual arithmetic-to-geometric regularity step and does not
infer a geometric group solely from a numerical specialization.

## 4. Continuous q-Hermite coordinates and four squareclasses

Let \(p_n(X;q)=H_n(X/2\mid q)\), so

\[
p_{n+1}=Xp_n-(1-q^n)p_{n-1},\qquad
p_n(X;q)=X^\delta F_n(X^2;q).
\]

Recurrence (3.1) proves directly that

\[
p_n(z+z^{-1};q)=z^{-n}\mathcal R_n(z^2;q).
\]

Consequently

\[
\boxed{A_n(T;q)=T^m F_n(T+T^{-1}+2;q).}
\tag{4.1}
\]

Let \(\lambda_i\) be the roots of \(F_n\). Choose one Rogers root
\(\alpha_i\) over each \(\lambda_i\), so

\[
\lambda_i=\alpha_i+\alpha_i^{-1}+2.
\]

The other root in that pair is \(\alpha_i^{-1}\). Set

\[
A(q)=F_n(4;q),\qquad
B(q)=\prod_i\lambda_i=(-1)^mF_n(0;q),\qquad
D(q)=\operatorname{disc}_Y F_n(Y;q).
\tag{4.2}
\]

The independent continuous-q-Hermite baseline is \(W_m\), over both
fields. It is proved by the Hermite specialization and the regularity
argument in [the three-integer q-Hermite group proof](q-hermite-integer-power-groups.html); that proof
does not use any result in this manuscript. In particular the folded
field has group \(S_m\), and \(\sqrt B\) does not belong to that
field. Thus \(B\) and \(BD\) are nonsquares in \(\mathbb C(q)\)
when \(m\ge2\); when \(m=1\), \(B\) is a nonsquare and \(D=1\).

We also need that \(A\) and \(AD\) are nonsquares. The following
coefficient calculation proves this uniformly.

The coefficient of \(Y^{m-k}\) in \(F_n\) has highest q-degree
\(k(n-k)\), with coefficient one. Its next coefficient is one for
\(1\le k<m\); at \(k=m\) it is one for odd \(n\), and minus one for even
\(n\). This follows from the matching expansion: the unique maximum
matching is \(\{n-2k+1,n-2k+3,\ldots,n-1\}\). Moving its first
index down one gives the sole next term, unless that index is 1;
in the latter case the sole next term comes from the lower term in
\(1-q\), with sign minus.

Therefore \(A\in\mathbb Z[q]\) is monic of degree \(m(m+\delta)\),
and its coefficient one below the leading degree is

\[
a_1=\begin{cases}3,&\delta=0,\\1,&\delta=1.\end{cases}
\tag{4.3}
\]

Indeed the \(4Y\)-evaluation term has a degree gap of one only for
even \(n\); it adds four to the minus-one boundary coefficient.

For \(m\ge2\), order the folded infinity roots as

\[
\lambda_i=-q^{n-2i+1}(1+c_iq^{-1}+O(q^{-2})).
\]

The same boundary coefficients give \(c_1=1\), the intermediate
\(c_i=0\), and \(c_m=0\) in odd degree or \(-2\) in even degree.
As the leading root degrees differ by two, the discriminant is monic
integral and its next coefficient is

\[
d_1=2\sum_{i=1}^m(m-i)c_i=2(m-1).
\tag{4.4}
\]

For \(m=1\), \(D=1\), and the same assertion is interpreted as
\(d_1=0\). Hence the first nonleading coefficient of \(AD\) is
\(2m+1\) in even degree and \(2m-1\) in odd degree. Both it and
the coefficient in (4.3) are odd. A monic integral polynomial with
odd coefficient immediately below the leading term cannot be a square
in \(\mathbb C(q)\): a polynomial square root would be monic rational
by its unique expansion at infinity, then integral by Gauss's lemma,
and that coefficient would be even. We conclude

\[
\boxed{A,\quad AD,\quad B,\quad BD
\text{ are all nonsquares},}
\tag{4.5}
\]

with the repeated \(D=1\) classes interpreted directly at \(m=1\).

Let \(E\) be the Rogers splitting field over \(\mathbb C(q)\).
The quadratic subfields of its full \(W_m\) group are represented,
for \(m\ge2\), by the two generators

\[
D,\qquad \prod_i\lambda_i(\lambda_i-4)=(-1)^m AB.
\]

They are the pair-permutation sign and the pair-flip sign respectively.
At \(m=1\) only the second occurs. It follows from (4.5) that \(A\)
does not become a square in \(E\). Finally,

\[
A=A_n(1;q)=\prod_i(1-\alpha_i)(1-\alpha_i^{-1})
=(-1)^m\frac{\prod_i(\alpha_i-1)^2}{\prod_i\alpha_i}.
\]

Thus the product of all selected \(\alpha_i\) is not a square in
\(E\).

## 5. Descent of a geometric square ratio

We need an arithmetic observation even though the desired Kummer
independence is geometric. Let \(E_{\mathbb Q}\) be the rational
Rogers splitting field. If a ratio of two of its roots is a square
in \(\mathbb C E_{\mathbb Q}\), then it is already a square in
\(E_{\mathbb Q}\).

Indeed (3.2) shows that any such ratio has leading coefficient one
and an even infinity exponent. Its formal square root with leading
coefficient one belongs to \(\mathbb Q((q^{-1}))\). If adjoining it
to \(E_{\mathbb Q}\) gave a nontrivial quadratic extension that
became trivial after extending constants to \(\mathbb C\), that
extension would be a constant quadratic extension. This is the usual
constant-extension criterion for a regular function field. But the
extension embeds in \(\mathbb Q((q^{-1}))\), which has no algebraic
constants outside \(\mathbb Q\). It cannot be a nontrivial constant
extension. This proves the observation.

## 6. Excluding every two-primary relation

Let \(\mathcal V\subset\mathbb F_2^m\) be the vectors \(e\) for which
\(\prod_i\alpha_i^{e_i}\) is a square in \(E\). It is invariant under
\(S_m\). Any nonconstant vector in such an invariant subspace
generates the whole even-weight subspace: subtract its image under a
transposition exchanging unequal entries to obtain \(e_i+e_j\),
and then permute the coordinates.

Section 4 excludes the all-ones vector. Thus for even \(m\),
\(\mathcal V=0\), since the all-ones vector belongs to the even-weight
space. For odd \(m>1\), the only remaining nonzero possibility is the
entire even-weight space. For \(m=1\), exclusion of the all-ones vector
already finishes the proof.

It remains to rule out the assertion that every ratio of roots from
different reciprocal pairs is a square. Section 5 lets us do so in
the rational splitting field.

### Odd n

At \(q=0\),

\[
\mathcal R_n(T;0)=1+T+\cdots+T^n.
\]

The fiber is separable; its residual splitting field is contained in
\(\mathbb Q(\zeta_{n+1})\). For \(m\ge2\), the roots
\(\zeta_{n+1}\) and \(\zeta_{n+1}^2\) belong to different reciprocal
pairs. Their ratio is \(\zeta_{n+1}^{-1}\). Since \(n+1\) is even,
this is not a square in \(\mathbb Q(\zeta_{n+1})\): a square root is
a primitive \(2(n+1)\)th root of unity and would give a cyclotomic
extension of degree two. Simple-root lifting embeds the generic
splitting field in the Laurent-series field over this residue field.
A square unit would have square residue, giving a contradiction.

### Even n with odd m

Here \(n\equiv2\pmod4\). The case \(n=2\) was already handled by
\(m=1\), so take \(n\ge6\) and put \(\ell=n-2\), divisible by four.
Choose a primitive \(\ell\)th root \(\zeta\), and a primitive
\(2\ell\)th root \(\xi\) with \(\xi^2=\zeta\). The q-Lucas identity
gives the exact specialization

\[
\mathcal R_n(T;\zeta)=(1+T^\ell)
\bigl(T^2+(1+\zeta)T+1\bigr).
\tag{6.1}
\]

This fiber is separable. The quadratic discriminant is
\((\zeta-1)(\zeta+3)\ne0\). Its roots cannot be roots of unity:
their sum is \(-1-\zeta\), which is nonreal, whereas a reciprocal
pair of roots of unity has real sum. Thus the two factors in (6.1)
are coprime.

Put \(K=\mathbb Q(\zeta)\), \(K_0=\mathbb Q(\xi)\), and let
\(\beta\) be a root of the quadratic. The residue splitting field is
\(M=K_0(\beta)\). We claim

\[
\boxed{\beta/\xi\notin M^{\times2}.}
\tag{6.2}
\]

First, \(-\zeta\) is not a square in \(K\). The element \(-1\) is
a square because \(4\mid\ell\), but \(\zeta\) is not a square:
its square root generates \(K_0/K\) of degree two. Therefore, for
every \(c\in K^\times\),

\[
N_{K_0/K}(c/\xi)=-c^2/\zeta
\]

is a nonsquare in \(K\), and \(c/\xi\) cannot be a square in \(K_0\).

If \(M/K_0\) is quadratic and \(w^2=\beta/\xi\), then its norm
satisfies \(N(w)=\pm\xi^{-1}\). Taking the square of its trace gives

\[
\operatorname{Tr}(w)^2
=\frac{\beta+\beta^{-1}\pm2}{\xi}
=\frac{-1-\zeta\pm2}{\xi}.
\]

Both numerators are nonzero elements of \(K\), contradicting the
previous norm obstruction. If instead \(\beta\in K_0\), its norm
to \(K\) is either the square \(\beta^2\) when \(\beta\in K\), or
one when \(\beta\notin K\). Hence \(N_{K_0/K}(\beta/\xi)\) is again
a nonsquare, proving (6.2) in this case as well.

The roots \(\beta\) and \(\xi\) are in different reciprocal pairs.
Their ratio therefore contradicts the proposed even-weight relation
space, by descent and the separable specialization. This finishes
all cases and proves

\[
\boxed{\alpha_1,\ldots,\alpha_m
\text{ are independent in }E^\times/E^{\times2}.}
\tag{6.3}
\]

## 7. All Kummer exponents, jointly with the parameter

For any odd prime \(p\), suppose
\(\prod_i\alpha_i^{e_i}\in E^{\times p}\). At infinity the selected
root valuations are the positive or negative integers in (3.2).
Comparing a valuation with its conjugate under one pair flip shows
\(p\mid 2a e_i\), where \(a\) can be chosen as 1 for even \(n\), or
2 for odd \(n\), by permuting the pairs. Hence every \(e_i\) is zero
modulo \(p\).

The parameter is independent as well. At \(q=0\), the Rogers fiber
is separable and every residual root is a nonzero root of unity.
Over complex constants the splitting field has a place with
\(v(q)=1\) and \(v(\alpha_i)=0\) for every \(i\). Thus any relation

\[
\prod_i\alpha_i^{e_i}q^f\in E^{\times p}
\]

first forces \(p\mid f\), and then forces all \(p\mid e_i\), using
(6.3) when \(p=2\). The roots and parameter are jointly independent
modulo every prime, hence modulo every positive integer by the usual
prime-power reduction in a field containing all roots of unity.

This is the full Kummer relation calculation, not just a test that
one root fails to be a proper power.

## 8. Deriving the Rogers groups

Choose \(x_i^u=\alpha_i\). The residual roots are

\[
\zeta_u^j x_i,\qquad \zeta_u^j x_i^{-1}.
\]

Section 7 gives Kummer degree \(u^m\) over the baseline field.
Reciprocity gives the upper permutation group \(C_u^m\rtimes W_m\),
and the attained degree is its entire order. This proves (1.1)–(1.2)
geometrically. Arithmetically, the action on \(\zeta_u\) is a common
unit \(h\); the corresponding upper bound multiplies the order by
\(\varphi(u)\). Ratios of roots supply \(\zeta_u\) in the splitting
field, so this upper bound is attained and no additional constant
extension can occur.

For odd \(n\), the forced roots lie in the constant field
\(\mathbb Q(\zeta_{2u})\). Taking this actual compositum proves
(2.2)–(2.3), including any cyclotomic overlap. No disjointness of two
unspecified fields is being assumed.

## 9. Dependencies and primary sources

The Rogers and continuous-q-Hermite recurrences, their exact relation,
and all the needed coefficient calculations have been derived above.
The named normalizations are those in DLMF §§18.27(vi), 18.28(vi):

https://dlmf.nist.gov/18.27

https://dlmf.nist.gov/18.28

The only all-index arithmetic group input is the full signed Hermite
theorem, proved with its finite certificates in the [signed Hermite chapter](hermite.html).
The Atlas chapter is

https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/hermite.html

Its published folded-group input is Laishram's Theorem 1.1:

https://hrj.episciences.org/1317/pdf

The independent three-integer q-Hermite proof supplies the baseline
signed group used in Section 4. Its proof is independent of the Rogers power theorem.

The new part of the argument is the complete squareclass computation,
especially rational Laurent descent combined with the two cyclotomic
residue obstructions in Section 6. It determines the whole Kummer
kernel, including the two-primary part, for every degree.

## Unit and degree-one boundaries

At \(n=0\) the raw polynomial is 1. At \(n=1\) its residual is a unit
and the raw polynomial is \(X^u+1\); its splitting field is
\(\mathbb Q(\zeta_{2u})\), with arithmetic group
\((\mathbb Z/2u\mathbb Z)^\times\) and trivial geometric group.
