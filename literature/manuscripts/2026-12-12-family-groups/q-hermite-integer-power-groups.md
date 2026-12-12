# Three-integer q-Hermite recurrence: every power and its complete group

<span id="q-hermite-integer-power-groups-theorem"></span>

## Theorem

Let \(q\) be transcendental, let \(r,b\) be arbitrary integers, and let
\(s\ge1\). Define

\[
p_0=1,\qquad p_1=X,\qquad
p_{j+1}=Xp_j-q^{rj+b}(1-q^{sj})p_{j-1}.
\tag{1}
\]

Write \(n=2m+\delta\), with \(m\ge1\) and \(\delta\in\{0,1\}\), and put

\[
R_n(X;q)=p_n(X;q)/X^\delta=F_n(X^2;q).
\]

For every positive integer \(u\), put \(N=2u\). Then

\[
\boxed{\operatorname{Gal}(R_n(X^u;q)/\mathbb C(q))
=C_N^m\rtimes S_m=C_N\wr S_m.}
\tag{2}
\]

Over \(\mathbb Q(q)\), the exact group and constant field are

\[
\boxed{\operatorname{Gal}(R_n(X^u;q)/\mathbb Q(q))
=C_N^m\rtimes\bigl(S_m\times(\mathbb Z/N\mathbb Z)^\times\bigr),}
\tag{3}
\]

\[
\boxed{\operatorname{Const}=\mathbb Q(\zeta_N).}
\tag{4}
\]

The group acts on the labels \((i,j)\), \(1\le i\le m\), \(j\in\mathbb Z/N\mathbb Z\), through

\[
(i,j)\longmapsto(\pi(i),cj+v_i),
\qquad \pi\in S_m,\ v_i\in\mathbb Z/N\mathbb Z,
\ c\in(\mathbb Z/N\mathbb Z)^\times.
\tag{5}
\]

Geometrically \(c=1\). The orders are respectively \(N^m m!\) and
\(N^m m! \varphi(N)\). In particular the residual is irreducible over both
fields for every displayed choice. The full polynomial has exactly
the factorization

\[
p_n(X^u;q)=X^{u\delta}R_n(X^u;q),
\]

with one irreducible nonconstant residual. The zero root is fixed by
the Galois group and has multiplicity \(u\) when \(\delta=1\).
At \(n=0,1\) the residual is a unit, so its group is trivial.

The [continuous](continuous-q-hermite-power-groups.html), [discrete-I](discrete-q-hermite-i-power-groups.html), and [discrete-II](discrete-q-hermite-ii-power-groups.html) q-Hermite cases are
\((r,b,s)=(0,0,1)\), \((1,-1,1)\), and \((-2,1,1)\), respectively. Thus (2)–(4)
also give their complete groups under every power in the specified
monic coordinate.

## 1. Matching expansion and the two endpoint Newton polygons

Put \(a_j=q^{rj+b}(1-q^{sj})\). Induction in the recurrence gives

\[
F_n(Z;q)=\sum_{k=0}^m(-1)^k Z^{m-k}
\sum_{\substack{I\subset\{1,\ldots,n-1\}\\|I|=k,
\ I\text{ has no adjacent indices}}}\prod_{j\in I}a_j.
\tag{6}
\]

For such a set of size \(k\), its smallest possible sum of indices is
\(k^2\), attained uniquely at \(\{1,3,\ldots,2k-1\}\). Its largest possible sum
is \(k(n-k)\), attained uniquely at
\(\{n-2k+1,n-2k+3,\ldots,n-1\}\).

Write \(h=r+s\). When \(h>0\), the coefficient of \(Z^{m-k}\) has highest
q-exponent

\[
D_k^\infty=h k(n-k)+bk
\]

and leading coefficient \(1\). The Newton polygon at infinity has
width-one sides for the folded polynomial and gives its \(m\) roots
the distinct valuations

\[
v_\infty(\lambda_k)=-h(n-2k+1)-b,
\qquad 1\le k\le m.
\tag{7}
\]

All folded roots lie in \(\mathbb Q((q^{-1}))\), with leading coefficient \(-1\).
This follows by two-term Hensel lifting at each width-one side. In
particular the folded splitting field splits at infinity.

If \(r>0\), the lowest exponent of that coefficient at zero is
\(rk^2+bk\), with leading coefficient \((-1)^k\); hence

\[
v_0(\lambda_k)=r(2k-1)+b.
\tag{8}
\]

If \(r<0\), the lowest exponent instead is \(rk(n-k)+bk\), with the same
leading coefficient \((-1)^k\), and

\[
v_0(\lambda_k)=r(n-2k+1)+b.
\tag{9}
\]

In both (8) and (9) the roots are distinct rational Laurent branches,
with leading coefficient \(1\). Consecutive entries differ by \(2r\) up
to sign. We will not need an endpoint assertion at zero when \(r=0\).

## 2. The baseline group is W_m over both fields

### Arithmetic lower bound

Make the substitution

\[
q=1-\frac{t^2}{2s},\qquad X=tY.
\]

For every fixed \(j\),

\[
q^{rj+b}(1-q^{sj})=\frac j2t^2+O(t^4).
\]

Consequently \(t^{-n}p_n(tY;q)\) is monic with coefficients regular at
\(t=0\) and specializes to \(2^{-n}H_n(Y)\), where \(H_n\) is the
physicists' Hermite polynomial. After parity removal, the specialization
is

\[
\frac{H_n(Y)}{2^nY^\delta}.
\tag{10}
\]

The full signed Hermite theorem, already proved in the Atlas's
Hermite chapter, gives its group \(W_m=C_2^m \rtimes S_m\) over \(\mathbb Q\)
for every \(m\ge1\) and both parities. This is the physicists'
normalization; the split probabilists' polynomial of degree two is
not the specialization in (10).

A separable full-degree specialization has Galois group embedding
into the generic group over \(\mathbb Q(t)\), which in turn is a subgroup of
the original group over \(\mathbb Q(q)\). Negation of roots gives the upper
bound \(W_m\) for the original polynomial. Thus its arithmetic group
is exactly \(W_m\).

### Independent proof of regularity

This arithmetic lower bound by itself does not prove the geometric
statement. Let \(E\) be the splitting field of the residual over \(\mathbb Q(q)\).
We now prove \(E\cap\overline{\mathbb Q}=\mathbb Q\) for every \(r,b,s\).

If \(h>0\), the width-two Newton sides for the original \(X\) variable
and (7) imply that, after \(q=t^{-2}\), all roots lift in

\[
\mathbb Q(i)((t)),
\]

with leading terms

\[
\pm i\,t^{-[h(n-2k+1)+b]}.
\]

The initial equation on each side is exactly \(Z^2+1\); its roots are
simple. The lift remains valid if one displayed exponent is zero.
Thus the constant field embeds in \(\mathbb Q(i)\).

On the other hand, at \(q=1/2\) all recurrence coefficients \(a_j\) are
strictly positive rational numbers. The recurrence is the characteristic
polynomial recurrence of a real symmetric tridiagonal matrix with
nonzero off-diagonal entries \(\sqrt{a_j}\). Its eigenvalues are real and
simple: a first coordinate determines an eigenvector recursively, and
cannot be zero. Simple-root lifting at this fiber embeds \(E\) into
\(E_0((q-1/2))\) for a totally real splitting field \(E_0\). An element of
this Laurent-series field algebraic over \(\mathbb Q\) is constant, so the
constant field also admits a real embedding. The only subfield of
\(\mathbb Q(i)\) admitting one is \(\mathbb Q\).

If \(h\le0\), then \(r<0\). Formula (9), now for the original variable
after \(q=t^2\), gives all roots in \(\mathbb Q((t))\) with leading terms

\[
\pm t^{r(n-2k+1)+b}.
\]

The initial equation is \(Z^2-1\). Thus the constant field is directly
\(\mathbb Q\) in this case as well. This avoids relying on an arithmetic change
of variable involving \(i\).

It follows that the geometric group is also \(W_m\). Therefore the
folded splitting field has group \(S_m\), and the folded roots
\(\lambda_1,\ldots,\lambda_m\) are independent modulo squares in that field.

## 3. The root product has primitive finite divisor

Let

\[
c(q)=\prod_{i=1}^m\lambda_i=(-1)^m F_n(0;q).
\]

We prove that the multiplicities of its zeros at nonzero finite points
have gcd one. Monomial factors in \(q\) and nonzero constants do not
affect this assertion.

For \(n=2m\), the unique perfect matching gives

\[
c(q)=q^{rm^2+bm}\prod_{j=1}^m(1-q^{s(2j-1)}).
\tag{11}
\]

At a primitive \(s(2m-1)\)th root of unity, precisely the last factor
vanishes and does so simply. This includes \(m=1\).

For odd \(n=2m+1\), first suppose \(h>0\). The maximal matchings are

\[
I_j=\{1,3,\ldots,2j-1\}\cup
\{2j+2,2j+4,\ldots,2m\},\qquad 0\le j\le m.
\]

Their index sums are \(m(m+1)-j\). Thus the leading exponent of
\(F_n(0;q)\) is

\[
D=h m(m+1)+bm,
\]

with coefficient one, from \(I_0\). If \(h<2s\), its first lower exponent
is \(D-h\), contributed uniquely by the leading term of \(I_1\), with
coefficient \(1\). If \(h>2s\), the first lower exponent is \(D-2s\),
contributed uniquely by changing the factor indexed by 2 in \(I_0\)
to its lower term, with coefficient \(-1\).

After extracting the lowest q-monomial, the resulting polynomial is
monic integral and its first nonzero coefficient below the leading
term is \(1\) or \(-1\). Such a polynomial cannot be a proper power in
\(\mathbb C[q]\): a monic polynomial root of a monic rational polynomial has
rational coefficients by its unique formal expansion at infinity;
Gauss's lemma then makes them integral. The first nonleading
coefficient of an \(\ell\)th power would be divisible by \(\ell>1\).
Therefore its zero multiplicities have gcd one.

In the remaining case \(h=2s\), equivalently \(r=s\), direct induction in
the recurrence (or the finite discrete-q-Hermite-I expansion) gives

\[
c(q)=q^{sm^2+bm}
\frac{1-q^{s(2m+1)}}{1-q^s}
\prod_{j=1}^m(1-q^{s(2j-1)}).
\tag{12}
\]

A primitive \(s(2m+1)\)th root of unity is a simple zero and does not
zero any denominator or other factor.

Finally, if \(h\le0\), invert \(q\) and replace \(X\) by \(iX\). The resulting
recurrence has parameters

\[
(r',b',s)=(-r-s,-b,s),\qquad r'+s=-r>0.
\tag{13}
\]

Its folded roots are the negatives of the original folded roots after
parameter inversion. This preserves all nonzero finite multiplicities,
so the same result follows. This use of \(i\) concerns only a geometric
divisor assertion and does not enter the arithmetic regularity proof.

## 4. A monomial-cover lemma for joint Kummer independence

The following lemma deals with all prime divisors of \(\gcd(r,s)\) and
does not require a coprimality assumption on a covering degree.

**Lemma.** Let \(K\) contain an algebraically closed constant field of
characteristic zero. Suppose \(x_1,\ldots,x_m,t\) are independent in
\(K^\times/K^{\times p}\), where \(p\) is prime. Suppose \(z^d=t\) has degree
\(d\) over \(K\). Then \(x_1,\ldots,x_m,z\) are independent modulo pth powers
in \(K(z)\). The same remains true after replacing every \(x_i\) by
\(z^b x_i\), for any integer \(b\).

**Proof.** The extension is cyclic, with generator \(\sigma(z)=\zeta_d z\).
Suppose

\[
\beta^p=x_1^{e_1}\cdots x_m^{e_m}z^f,
\qquad \beta\in K(z).
\]

Then \((\sigma(\beta)/\beta)^p=\zeta_d^f\), so \(\sigma(\beta)/\beta\) is a
constant. Its dth power is one; write it as \(\zeta_d^j\). The eigenspaces
for the cyclic action, using the basis \(1,z,\ldots,z^{d-1}\), are \(Kz^j\).
Thus \(\beta=a z^j\) for \(a\in K\). Comparing powers gives

\[
x_1^{e_1}\cdots x_m^{e_m}=a^p t^\ell,
\qquad pj-f=d\ell.
\]

Joint independence in \(K\) forces every \(e_i\) and \(\ell\) to be divisible
by \(p\); the displayed equation then forces \(p\mid f\). Replacing \(x_i\) by
\(z^b x_i\) just replaces \(f\) by \(f+b \sum_i e_i\). This proves the lemma.
The argument includes \(p\mid d\). **End of proof.**

## 5. Odd-prime Kummer independence

First assume \(\gcd(r,s)=1\). By (13), it suffices geometrically to treat
\(h>0\); multiplying a folded root by \(-1\) and inverting the parameter
do not affect joint pth-power independence over algebraically closed
constants.

Let \(L/\mathbb C(q)\) be the folded splitting field, whose group is \(S_m\) by
Section 2. Fix an odd prime \(p\), and suppose

\[
\lambda_1^{e_1}\cdots\lambda_m^{e_m}q^f\in L^{\times p}.
\tag{14}
\]

Since \(\gcd(r,h)=\gcd(r,s)=1\), at least one of \(r,h\) is nonzero modulo
\(p\). If \(p\) does not divide \(h\), use the split infinity valuations
(7). If it divides \(h\), use (8) or (9); then \(r\) is nonzero modulo
\(p\). In either case the valuation list is an arithmetic progression
with consecutive difference invertible modulo \(p\).

All permutations of this list occur at conjugate places because the
folded group is \(S_m\). Assigning consecutive values to any two
coordinates and swapping them in (14) forces

\[
e_1\equiv\cdots\equiv e_m\equiv e\pmod p.
\tag{15}
\]

For \(m=1\) this assertion is automatic and no swap is required. After
removing pth powers from (14), it says that \(c(q)^e q^f\) is a pth
power in \(L\).

If this rational function were not a pth power in \(\mathbb C(q)\), its pth
root would generate a cyclic degree-p subextension of the \(S_m\)
splitting field. That is impossible: \(S_m\) has no odd-order cyclic
quotient, including \(m=1,2\). Thus it is already a pth power in \(\mathbb C(q)\).
Section 3's primitive finite divisor forces \(p\mid e\); the order of \(q\)
at zero or infinity then forces \(p\mid f\). This proves the joint
independence of \(\lambda_1,\ldots,\lambda_m,q\) for every odd prime.

Now let \(d=\gcd(r,s)\) be arbitrary. Put \(r_0=r/d\), \(s_0=s/d\) and
consider the seed recurrence with parameters \((r_0,0,s_0)\) and
parameter \(t\). Its folded roots \(\mu_i(t)\) obey the just-proved joint
independence. Its folded splitting field splits at infinity, after
the harmless inversion in (13) if needed, so \(t\) has a place of
valuation \(1\) or \(-1\). Hence \(z^d=t\) has degree exactly \(d\), for
example by the valuation degree criterion.

Set \(t=q^d\). Scaling the squared coordinate in the recurrence gives
exactly

\[
\lambda_i(q)=q^b\mu_i(q^d).
\tag{16}
\]

The original folded splitting field is therefore \(L_0(q)\), where
\(L_0\) is the seed folded splitting field. The lemma in Section 4
shows that the roots in (16), together with \(q\), remain independent
modulo every odd prime. This handles all common divisors and all
integer shifts \(b\).

## 6. All exponents and the exact groups

Section 2 gives independence of the folded roots modulo squares.
Section 5 gives their independence modulo every odd prime. Therefore
they are independent modulo every positive integer \(N\) in the Kummer
sense. Here is the elementary prime-power reduction: if

\[
\prod_i\lambda_i^{e_i}=w^{p^a}
\]

and not all \(e_i\) are divisible by \(p^a\), divide their exponents by
their common smallest p-power. The resulting product is a pth power,
up to a root of unity. Every root of unity is itself a pth power in
the constant field, contradicting the independence modulo \(p\).
Applying this to each prime-power divisor of \(N\) proves the claim.

Kummer theory now gives

\[
[L(\lambda_1^{1/N},\ldots,\lambda_m^{1/N}):L]=N^m.
\]

The polynomial \(R_n(X^u)=F_n(X^{2u})\) has roots
\(\zeta_N^j \beta_i\), where \(\beta_i^N=\lambda_i\). Its geometric group
lies in \(C_N\wr S_m\); the preceding degree, together with the folded
group \(S_m\), attains the order of this upper bound. Thus it is exactly
the group in (2), with no extension-splitting assumption needed.

Arithmetically, every automorphism permutes the folded roots and acts
on \(\zeta_N\) by a common unit \(c\in(\mathbb Z/N\mathbb Z)^\times\). Hence it has exactly the
form (5), giving the upper bound in (3). The splitting field contains
\(\zeta_N\), since it contains the ratio of two successive roots in any
nonzero block. Its arithmetic order is therefore at least the
geometric order times \(\varphi(N)\). This equals the entire upper bound,
so equality holds. It also proves that the constant field is exactly
\(\mathbb Q(\zeta_N)\). The transitivity of the geometric group proves all the
irreducibility assertions and completes the theorem.

## 7. Checks, sources and precise provenance

The only pre-existing all-index group input is the full signed
Hermite theorem. The relevant Atlas chapter is the [signed Hermite proof](hermite.html).

Its folded \(S_m\) theorem is Laishram, *On the Galois groups of
generalized Laguerre polynomials*, Theorem 1.1 at parameters \(\pm\tfrac12\):

https://hrj.episciences.org/1317/pdf

The Atlas chapter adds the explicit sign-kernel argument, using local
cycles and the prime intervals of Cullinan–Hajir, Theorem 1:

https://faculty.bard.edu/cullinan/papers/prescribed_submitted.pdf

Neither of those two papers alone is being cited as proving the
entire signed theorem in exactly our normalization.

The existing strong-irreducibility chapter provided the matching
expansion and primitive-root-product observation used above; both
arguments have been reproduced, and the regularity proof was extended
directly to \(r+s\le0\) to avoid an arithmetic twist ambiguity:

https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/q-hermite-integer-recurrence-q-hermite-three-integer-powers.html

The classical normalizations and discrete finite expansions are in
DLMF §§18.27(vii), 18.28(vi):

https://dlmf.nist.gov/18.27

https://dlmf.nist.gov/18.28

As a boundary check, exact squarefree decompositions were made for
all \(n=2,3\), \(-8\le r\le8\), \(1\le s\le8\) (272 polynomials), confirming gcd
one for the multiplicities of the nonzero zeros of the folded root
product. The parameter \(b\) only changes its q-monomial. These checks
illustrate the low-index formulas; the all-index proof is Sections
1–6 and does not extrapolate from them.
