# Centered Hahn groups at fifteen symmetric shapes

## All degrees and both powers {#centered-hahn-full-groups-theorem}

Let \(n=2m+\epsilon\ge2\), \(\epsilon\in\{0,1\}\), and take
\[
r\in\{0,1,\ldots,13\}\cup\{3/2\}.
\]
Write \(Q_n\) for the [Hahn polynomial](https://dlmf.nist.gov/18.20.E5)
and center its monic normalization at \(x=N/2\). With \((a)_j\) the
rising factorial, define
\[
\begin{aligned}
h_{n,r}(X,N)&=\frac{(r+1)_n(-N)_n}{(n+2r+1)_n}
              Q_n(X+N/2;r,r,N),\\
h_{n,r}(X,N)&=X^\epsilon F_{n,r}(X^2,N),\\
R_{n,r}(X,N)&=F_{n,r}(X^2,N).
\end{aligned}
\]
Cancellation in the finite sum gives a polynomial in \(X,N\).
Equivalently, for fixed \(r\) put \(h_0=1\), \(h_1=X\) and use the
[monic centered recurrence](https://dlmf.nist.gov/18.22#i)
\[
\begin{aligned}
h_{j+1}&=Xh_j-\lambda_j h_{j-1},\\
\lambda_j&=\frac{j(j+2r)(N-j+1)(N+j+2r+1)}
 {4(2j+2r-1)(2j+2r+1)} .
\end{aligned}
\tag{1}
\]

**Theorem.** The degree-\(m\) polynomial \(F_{n,r}(Z,N)\) has group
\(S_m\) over both \(\mathbb Q(N)\) and \(\mathbb C(N)\).
For integers \(d,b\ge1\) put \(k=2d\). The polynomials
\[
R_{n,r}(X^d,N),\qquad R_{n,r}(X^d,n-1+Y^b)
\]
are irreducible of degree \(km\) over the respective function fields
with rational or complex constants. In each case the groups are
\[
\begin{aligned}
G_{\rm geom}&=C_k^m\rtimes S_m=C_k\wr S_m,\\
G_{\rm arith}&=C_k^m\rtimes
      \bigl(S_m\times(\mathbb Z/k\mathbb Z)^\times\bigr).
\end{aligned}
\tag{2}
\]
The arithmetic splitting field has constant field \(\mathbb Q(\zeta_k)\)
and degree \(k^m m!\varphi(k)\) over the indicated rational function
field. The cutoff \(N\), or \(Y\) in the second polynomial, remains
transcendental.

For roots \(w_i\) of the folded polynomial choose \(\beta_i^k=w_i\).
Label the roots by \((i,a)\), meaning \(\beta_i\zeta_k^a\). Then
\((v,\sigma,u)\) sends
\[
(i,a)\longmapsto(\sigma i,ua+v_{\sigma i}).
\]
The geometric action has \(u=1\). In odd degree restoring the central
factor contributes exactly \(X^d\) and leaves the splitting field
unchanged. The residuals at \(n=0,1\) are units.

For arbitrary shifts of \(X^d\) see the separate
[irreducibility theorem](hahn-fixed-shape-irreducibility.html).
Formula (2) concerns the unshifted centered input.

## The action on root squares

By [the centered branch proof](iliev-xu-hahn-irreducibility.html#centered-theorem)
the parity residual \(R_{n,r}\) is irreducible over \(\mathbb C(N)\).
So is its fold \(F_{n,r}\), since a factorization would persist under
\(Z=X^2\). Write \(B_{n,r}\) for the resulting transitive group on
the \(m\) root squares.

At \(N=n-1\) the terminating sum gives
\[
h_{n,r}(X,n-1)=\prod_{j=0}^{n-1}\left(X+\frac{n-1}{2}-j\right).
\tag{3}
\]
The \(m\) folded roots are distinct nonzero rational squares. Thus
the folded splitting field embeds by Hensel lifting into
\(\mathbb Q((N-n+1))\). Any element of that Laurent series field
algebraic over \(\mathbb Q\) lies in \(\mathbb Q\), as follows by
differentiating its separable minimal polynomial. Hence the folded
splitting extension is regular, and its arithmetic and geometric
permutation groups coincide. We can therefore use arithmetic
specializations and inertia to study \(B_{n,r}\).

## Cycles for the integral shapes

Assume \(r\) is integral. Let \(p\) be an odd prime with
\(n+2r<p\le2n+2r\), and put
\[
s=p-n-2r-1,\qquad
\ell=\frac{n-s}2=\frac{2n+2r+1-p}2 .
\tag{4}
\]
Then \(0\le s<n\) and \(s\equiv n\pmod2\). We show that
\(B_{n,r}\) contains a single \(\ell\)-cycle fixing all remaining
letters when \(\ell>1\).

Use the Gauss \(p\)-adic valuation on \(\mathbb Q(N)\). In
\[
Q_n(x;r,r,N)=\sum_{j=0}^n
\frac{(-n)_j(n+2r+1)_j(-x)_j}{(r+1)_j(-N)_j\,j!},
\]
every denominator has valuation zero. The two upper numerical
parameters reduce to \(s+2r+1,-s\) in that order. Interchanging them
gives
\[
Q_n(x;r,r,N)\equiv Q_s(x;r,r,N)\pmod p.
\]
The degree-\(n\) coefficient has valuation one, since
\((n+2r+1)_n\) contains \(p\) exactly once. The degree-\(s\)
coefficient is a unit since \(2s+2r<p\). Centering by \(N/2\),
dividing by \(X^\epsilon\) and folding in \(Z=X^2\) preserves the
endpoint valuations. The folded reduction has degree \(m-\ell\).
It is separable with nonzero constant coefficient. Indeed, after
monic normalization the grid at \(N=s-1\) in (3) has distinct
noncentral squares modulo \(p\), as \(s<p\) and no two grid roots
coincide modulo \(p\). The cases \(s=0,1\) give constant folds.

Thus \(m-\ell\) roots lift unramified. The remaining Newton edge
has width \(\ell\) and height one. To see the inertia action directly,
write \(Z=W/\pi\) with \(\pi^\ell=p\), and multiply the folded
polynomial by \(\pi^{m-\ell}\). Its reduction has the form
\(W^{m-\ell}(a+bW^\ell)\) with \(ab\ne0\). Since \(\ell<p\), the
nonzero roots are simple over a separable residue extension and lift
by Hensel's lemma. Over an unramified extension containing their
residues and \(\mu_\ell\), the substitution
\(\pi\mapsto\zeta_\ell\pi\) cycles the \(\ell\) roots of negative
valuation and fixes the other roots. This proves the cycle assertion associated with (4).

### Excluding proper blocks {#block-test}

In a transitive group of degree \(m\), a single \(c\)-cycle excludes
a block size \(h\mid m\), \(1<h<m\), if \(c>h\) and \(h\nmid c\).
If the cycle preserves each block, its support fits inside one block.
Otherwise a moved block contains only moved points and the entire
support is a union of moved blocks.

Set
\[
P=n+2r+1+\epsilon=2m+2r+1+2\epsilon.
\]
A prime \(p=P+2j\) with \(3\le j<m/2\) gives a cycle of length
\(m-j\). Every nontrivial block size is at most \(m/2\), so must
divide every such \(j\) as well as \(m\). If their common divisor
is one, the group is primitive. By [Jones, Corollary 1.3](https://arxiv.org/pdf/1209.5169#page=2),
a primitive group containing a nontrivial cycle fixing at least
three points contains \(A_m\). This use of Jones depends on the
classification of finite simple groups. An even cycle length then
supplies an odd permutation, proving \(B_{n,r}=S_m\).

### An explicit prime interval {#prime-interval}

**Lemma.** For every odd \(P\ge2^{20}\) define
\[
\mathcal P=\{p\ \text{prime}:P+4<p\le5P/4\},\qquad
\mathcal J=\{(p-P)/2:p\in\mathcal P\}.
\]
Then \(\gcd\mathcal J=1\) and \(\mathcal J\) contains both parities.

**Proof.** Put \(x=5P/4\). For each reduced class \(a\) modulo
\(t\in\{1,3,4,5,7,11\}\), write
\(\vartheta(y;t,a)=\sum_{p\le y,\ p\equiv a\bmod t}\log p\).
From [Ramaré–Rumely, Theorems 1 and 2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf#page=2),
\[
\vartheta(x;t,a)-\vartheta(P;t,a)
\ge\frac{P}{5\varphi(t)}.
\tag{5}
\]
Indeed the main term is \(P/(4\varphi(t))\). For \(x\le10^{10}\)
the combined error is at most
\(4.144\sqrt x<5\sqrt P\le P/(20\varphi(t))\), since
\(\sqrt P\ge1024\) and \(\varphi(t)\le10\). For \(x\ge10^{10}\),
their bound for the maximum over all arguments up to \(x\) gives
combined error at most \(2(0.004560)x/\varphi(t)=0.0114P/\varphi(t)\).
This includes intervals crossing \(10^{10}\).

Deleting at most two primes in \((P,P+4]\) leaves
\[
|\mathcal P|\ge\frac{P}{5\log x}-2\ge\frac{P}{8\log P}.
\tag{6}
\]
Indeed \(\log x\le(3/2)\log P\) and \(P/\log P>240\).
Every displayed reduced class still has at least
\(P/(75\log P)-2>0\) primes. The two odd classes modulo four give
both parities of \(j\).

Suppose a prime \(q\) divides every \(j\). Parity excludes \(2\),
and reduced classes different from \(P\bmod q\) exclude
\(3,5,7,11\). We have \(q\le P/8\), and \(q\nmid P\), since otherwise
each \(p\) would be divisible by \(q<p\). For
\(13\le q\le\sqrt P\), all the primes are in a single reduced class
modulo \(q\). By [Montgomery–Vaughan, Theorem 2, (1.10)](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3),
the interval Brun–Titchmarsh bound gives
\[
|\mathcal P|<
\frac{P/2}{(q-1)\log(P/(4q))}
\le\frac{5P}{48\log P}<\frac P{8\log P}.
\]
Here \(\log(P/(4q))\ge(2/5)\log P\) since \(P\ge2^{20}\).
For \(q>\sqrt P\), even the number of integers in this residue
class is bounded by \(\sqrt P/4+1<P/(8\log P)\). Both contradict
(6). \(\square\)

For \(0\le r\le13\) and \(P\ge2^{20}\) we have
\(m\ge(P-29)/2\). Thus every \(j\in\mathcal J\) satisfies
\(3\le j\le P/8<m/2\), and the corresponding prime satisfies the
bounds in (4). This settles all integral shapes in this range.

### The bounded range and its certificates

For \(P<2^{20}\) the sieve in `hahn_prime_bridge.cpp` checks every
pair \((r,n)\). It tests the stronger condition that some admissible
\(j\) has \(\gcd(j,m)=1\) and some admissible \(j\) makes \(m-j\)
even. The exhaustive breakdown is

| Argument | Number of pairs |
|---|---:|
| Stronger sieve condition | 14,679,495 |
| Other cycles from (4) or transitivity in degree at most two | 291 |
| Supplementary modular factorizations | 54 |
| **Total** | **14,679,840** |

The largest index among the 345 exceptions to the sieve condition
is \(97\). In the last 54 cases the verifier
`verify_hahn_small_certificates.py` checks 72 squarefree modular
factorizations of specialized polynomials. It reconstructs the folded
coefficients from (1), multiplies the recorded monic factors, checks
squarefreeness, and proves irreducibility of every degree-\(e\)
factor \(g\) modulo its prime \(p\) by
\[
Z^{p^e}\equiv Z\pmod g,\qquad
\gcd(g,Z^{p^{e/\ell}}-Z)=1
\quad\text{for every prime }\ell\mid e.
\]
Each squarefree reduction first gives a separable characteristic-zero
specialization, then a Frobenius element with precisely the listed
cycle lengths. Its action embeds in the arithmetic group and hence in
the geometric group by regularity. When a length is coprime to every
other length, raising the permutation to the least common multiple of
the other lengths isolates one cycle of that length.

The verifier uses the block test, then Jones and odd parity, or the
elementary fact that a primitive group containing a transposition
is symmetric. For the latter, the connected components of the graph
of conjugate transpositions are blocks, so the graph is connected,
and its edge transpositions generate \(S_m\). In degree three
transitivity and odd parity suffice. In degree four, transitivity and
a 3-cycle force the order to be divisible by 12, so odd parity forces
\(S_4\). For \(m\le2\) transitivity suffices.

A second verification, `arithmetic_hahn_stdlib_verify.py`, checks
the same 54 cases with 95 modular factorizations. These exhibit the
two cycle types \((m-1,1)\) and \((2,1,\ldots,1)\), which coincide
for \(m=3\). This provides a separate finite check of the same
integral-shape conclusion.

## The half-integral shape {#half-shape}

Put \(r=3/2\). For \(t=1/N\), the limiting monic polynomial is
\[
\left.t^{2m}R_{n,r}(Z/t,1/t)\right|_{t=0}
=\frac{n!}{(n+2r+1)_n}\frac{P_n^{(r,r)}(2Z)}{Z^\epsilon}.
\tag{7}
\]
This follows from the terminating series by retaining the leading
homogeneous terms and using Jacobi parity. The noncentral roots are
simple, and \(P_n^{(3/2,3/2)}\) is proportional to \(C_n^{(2)}\).
Folding (7) therefore gives a separable fiber. Hensel lifting
embeds its arithmetic group in \(B_{n,3/2}\).

By the [order-two Gegenbauer theorem](gutkin-gegenbauer-groups.html#sel-gu-group)
and its square-class table, this numerical pair group contains \(A_m\).
The underlying [primitivity argument](gutkin-trace-primitivity.html#sel-gu-prim)
and [alternating containment](gutkin-trace-alternating.html#sel-gu-alternating)
are separate from the present Hahn calculation. The Gutkin index
there is \(n+2\), so the pair degree is \(m\).
For \(n\ge4\), the only cases in which that group is alternating
are listed below. The letters \(a,b_0\) denote positive integers.

| \(n\bmod4\) | Condition at the limit | Necessary progression | Tail length |
|---|---|---|---:|
| \(0\) | \(n+3=3b_0^2\) | \(n=4u\) | 4 |
| \(1\) | \(n+2=3b_0^2,\ n+1=2a^2\) | \(n=16u+1\) | 6 |
| \(2\) | \(n+2=a^2,\ n+1=3b_0^2\) | \(n=8u+2\) | 8 |
| \(3\) | \(n+3=6b_0^2\) | \(n=16u+3\) | 10 |

The last three progressions follow from the square of an odd
integer being \(1\bmod 8\). For \(n\ge4\) the smallest possible
indices in the four progressions are \(4,17,10,19\). Thus the stated
tails have length at most \(n\). The indices \(n=2,3\) have \(m=1\)
and trivial folded group.

### Four tail discriminants

For a tail of length \(h\in\{4,6,8,10\}\), specialize
\(N=n-h-1\). The recurrence gives
\[
h_{n,r}(X,N)=h_{n-h,r}(X,N)H_h(X),
\]
where the first factor is a split grid and the second is defined by
\[
\begin{aligned}
H_0&=1,\qquad H_1=X,\\
H_j&=XH_{j-1}+c_{h,j}(n)H_{j-2}\quad(2\le j\le h),\\
c_{h,j}(n)&=
\frac{(j-1)(n-h+j-1)(n-h+j+2)(2n-2h+j+2)}
 {16(n-h+j)(n-h+j+1)}.
\end{aligned}
\tag{8}
\]
For \(n>h\) the coefficient \(\lambda_{n-h}=0\) in (1) separates
the two blocks. When \(n=h\), the first factor is \(1\) and the
same tail recurrence is simply (1). All \(c_{h,j}(n)>0\).
Consequently \(i^{-j}H_j(iX)\) has a positive symmetric recurrence.
Its roots are real and simple, and for even \(j\) none is zero.
Writing \(H_h(X)=G_h(X^2;n)\), we find that the roots of \(G_h\)
are distinct and negative. The noncentral grid squares are distinct
positive rational numbers. The folded fiber is therefore separable
and its discriminant has the square class of
\(D_h(n)=\operatorname{disc}G_h(Z;n)\), by the product formula.

The following coefficient congruences are in \(\mathbb Z[u]\).
In every row \(M_h\) is a rational square and \(M_hD_h\) is an
integer polynomial after substitution.

| \(h\) | Substitution | \(M_h\) | \(M_hD_h\) |
|---|---|---|---|
| \(4\) | \(n=4u\) | \(2^4(n+1)^2\) | \(2\bmod 4\) |
| \(6\) | \(n=16u+1\) | \(2^{10}(n+1)^4\) | \(5\bmod 8\) |
| \(8\) | \(n=8u+2\) | \(2^{20}(n+1)^6\) | \(2\bmod 4\) |
| \(10\) | \(n=16u+3\) | \(2^{36}(n+1)^8\) | \(3\bmod 8\) |

For example \(2^4(n+1)^2D_4(n)=6n^4-3n^3-38n^2+17n+82\).
For clarity, define \(E_h(n)=2^{a_h}(n+1)^{h-2}D_h(n)\) with
\((a_4,a_6,a_8,a_{10})=(4,16,26,50)\). The full numerator
congruences underlying the table are
\[
\begin{aligned}
E_4(4u)/2&\equiv2u+1\pmod8,\\
E_6(16u+1)/2^6&\equiv5\pmod8,\\
E_8(8u+2)/2^7&\equiv4u^2+2u+5\pmod8,\\
E_{10}(16u+3)/2^{14}&\equiv3\pmod8 .
\end{aligned}
\tag{9}
\]
A rational square that is an integer must be an integer square.
Thus the four discriminants are nonsquares in their respective
progressions.

### Exact verification of the polynomial identities

The coefficients in `hahn_half_uniform_tail_certificates.json` are
verified by `verify_hahn_half_uniform_group.py`. Here is the
degree argument that makes finite verification sufficient. Put
\(l=h/2\). After clearing the denominators in (8), the coefficient of
\(Z^{l-j}\) in \(G_h\) has denominator dividing a constant times
\(n+1\), with numerator of degree at most \(j+1\) over that common
denominator. The verifier checks this for all four tails by exact
cross multiplication. The monic discriminant has weighted degree
\(l(l-1)\), assigning weight \(j\) to that coefficient, and ordinary
degree at most \(2l-2\). It follows that \(E_h\) has degree at most
\(l^2+l-2\). Checking its equality with the recorded polynomial
at \(l^2+l-1\) distinct integer arguments therefore proves the
identity. The four verifications use \(5+11+19+29=64\) exact
Sylvester determinants, followed by coefficientwise verification of
(9). The coefficient of every term, including constant square
multipliers, enters this calculation.

A separable specialization with nonsquare discriminant supplies
an odd permutation. Together with \(A_m\le B_{n,3/2}\) this proves
\(B_{n,3/2}=S_m\) in every degree.

## Independent rotations and displaced cutoff powers {#radical-kernel}

This step applies more generally for every real \(r>-1\) or
\(r<1/2-n\) in the [centered irreducibility theorem](iliev-xu-hahn-irreducibility.html#centered-theorem),
using its canceled recurrence at \(r=-1/2\). For these shapes write
\(B_{n,r}\) for the transitive folded geometric group, without assuming
that it is symmetric.

By [the zero-crossing argument](iliev-xu-hahn-irreducibility.html#primitive-zero),
\(F_{n,r}(Z,N)\) has a cutoff \(N_*\) with distinct folded roots
where exactly one vanishes, to order one. Take \(N_*=0\) for even
\(n\), and the first zero of the folded constant term in \((0,1)\)
for odd \(n\). All folded roots lift to power series in \(N-N_*\)
over \(\mathbb C\). Every unit has a \(k\)-th root in this ring.
Adjoining a \(k\)-th root of the one vanishing branch gives totally
ramified inertia of order \(k\) rotating precisely one root block.
Transitivity of \(B_{n,r}\) supplies each individual rotation by
conjugation. Since the ambient geometric group acts by block
permutations and rotations, it is exactly \(C_k^m\rtimes B_{n,r}\).

At the split cutoff \(N=n-1\) all folded roots are nonzero and
distinct, hence all \(km\) powered roots are simple and the entire
splitting extension is unramified there. The cyclic extension
\(Y^b=N-n+1\) is totally ramified at this point, as is every nontrivial
subextension. The intersection of these two extensions is therefore
\(\mathbb C(N)\), proving that the geometric group is unchanged
after every displaced cutoff power.

For \(K=\mathbb Q(r)\) the folded group is regular by (3), also
at the split fiber \(Y=0\) of the displaced family. The arithmetic
splitting field contains \(\zeta_k\) as a ratio of two roots in
one block. Over \(K(\zeta_k)\) with the relevant variable adjoined,
the folded roots followed by one radical per block give degree at
most \(k^m|B_{n,r}|\). This bound is attained already over complex
constants. Hence the exact algebraic constants over \(K\) are
\(K(\zeta_k)\), and the arithmetic group is
\[
C_k^m\rtimes
\bigl(B_{n,r}\times\operatorname{Gal}(K(\zeta_k)/K)\bigr).
\]
Indeed the action embeds into this group by the root labeling in
(2), and the orders agree. For the fifteen rational shapes treated
above \(K=\mathbb Q\) and \(B_{n,r}=S_m\), which proves (2).

## Sources and verification

* NIST Digital Library of Mathematical Functions, [Hahn polynomials](https://dlmf.nist.gov/18.20.E5) and [three-term recurrence](https://dlmf.nist.gov/18.22#i).
* G. A. Jones, [Primitive permutation groups containing a cycle](https://arxiv.org/abs/1209.5169), *Bulletin of the Australian Mathematical Society* **89** (2014), 159–165, Corollary 1.3.
* O. Ramaré and R. Rumely, [Primes in arithmetic progressions](https://doi.org/10.1090/S0025-5718-96-00669-2), *Mathematics of Computation* **65** (1996), 397–425, Theorems 1–2.
* H. L. Montgomery and R. C. Vaughan, [The large sieve](https://doi.org/10.1112/S0025579300004708), *Mathematika* **20** (1973), 119–134, Theorem 2.
* The [repository verification guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications) gives the commands for the integral sieve, modular factorizations and the four half-integral discriminant identities.
