# Laguerre polynomials at sixty-four half-integral parameters

## 1. Exact groups for all degrees and powers {#laguerre-half-integral-groups-theorem}

We determine the joint action on the roots of
\[
L_n^{(u+1/2)}(X^d),\qquad -18\le u\le45,\quad u\in\mathbb Z,\quad n,d\ge1,
\]

over \(\mathbb Q\). Set

\[
\begin{gathered}
f_{u,n}(Y)=(-1)^n n!L_n^{(u+1/2)}(Y),\\
\lambda=\prod_{j=1}^n(u+j+1/2),\qquad
\Delta=\prod_{j=2}^n j^j(u+j+1/2)^{j-1}.
\end{gathered}
\tag{1}
\]

The roots have product \(\lambda\) and the monic polynomial has
discriminant \(\Delta\). The product \(\lambda\) may be negative.
None of its factors is zero.

Every member is irreducible except at \((u,n)=(10,3)\), where the
complete irreducible factorization, for every \(d\), is

\[
L_3^{(21/2)}(X^d)
=-\frac1{48}(2X^d-15)(4X^{2d}-132X^d+1035).
\tag{2}
\]

[Theorem 8.1](half-integral-laguerre-powers.html#half-integral-laguerre-powers-theorem) proves this factorization and the irreducibility elsewhere. We now compute the arithmetic group. Some shapes have nonreal roots, so the proof must allow a negative root product and a norm which is a signed square.

For \(n\ge4\), the answer below uses only a finite list of exceptional
base groups, gcd, integer factorization, fundamental discriminants,
quadratic characters, and finite congruences. For \(n\le3\),
[the low-degree calculation](laguerre-half-integral-boundaries.html) gives an exact algorithm in fields of bounded degree followed by a cyclotomic square test. In particular it handles every exponent and the joint splitting field of both
factors in (2).

### The base permutation group

For every \(n\ge4\), let \(H=S_n\), except at the following
twelve pairs, where \(H=A_n\).

\[
\begin{split}
(u,n)\in\{&(-18,32),(-17,32),(-14,24),(-14,25),
(-13,24),(-13,25),\\
&(-10,16),(-9,16),(-6,8),(-6,9),(-5,8),(-5,9)\}.
\end{split}
\tag{3}
\]

These base groups are previously established theorems of Laishram, Nair and Shorey. They are not claimed as new results here. [An independent check of the unpowered groups](laguerre-half-integral-base-groups.html) supplies a second proof for \(n\ge5\). The [small-degree certificates](laguerre-half-integral-boundaries.html#small-seeds) include all quartics.

### The rational norm data

Put

\[
h=\gcd_{p\text{ prime}}|v_p(\lambda)|,\qquad
\lambda=(-1)^s v^h,\quad v>0,\quad s\in\{0,1\}.
\tag{4}
\]

Here \(v\) is a positive rational with primitive prime-valuation
vector. In this band \(h\) is always one or two. More precisely,
\(h=2\) exactly when \(u=-k\) and \(n=2k-2\), with
\(2\le k\le18\). We have \(h=1\) in all other cases. For \(n\ge4\),
the \(h=2\) list starts at \(k=3\). At such an index,

\[
\lambda=(-1)^{n/2}\left(\frac{(n-1)!!}{2^{n/2}}\right)^2.
\tag{5}
\]

Define

\[
g=(d,h),\quad e=d/g,\quad h'=h/g,\quad M=2d.
\tag{6}
\]

For a nonzero rational \(a\), let \(D(a)\) be the fundamental
discriminant of \(\mathbb Q(\sqrt a)\), and put \(D(a)=1\)
if \(a\) is a square. Whenever \(|D(a)|\mid M\), write
\(\chi_a\) for the character \((D(a)/z)\) on
\(U_M=(\mathbb Z/M\mathbb Z)^*\). In particular let \(D_v=D(v)\).

Define \(\varepsilon=2\) if \(e\) is even and \(D_v\mid M\).
Otherwise \(\varepsilon=1\). Let

\[
\mathcal T=\{(t,z)\in\mathbb Z/e\mathbb Z\times U_M:
(-1)^t=\chi_v(z)\text{ if }\varepsilon=2\}.
\tag{7}
\]

If \(H=A_n\), put \(J=1\) and impose no discriminant condition.
If \(H=S_n\), define \(J\) and the character \(\ell\) on
\(\mathcal T\) by the rules below.

* If \(|D(\Delta)|\mid M\), put \(J=2\) and
  \(\ell(t,z)=\chi_\Delta(z)\).
* Otherwise, if \(e\) is even and \(|D(\Delta v)|\mid M\),
  put \(J=2\) and \(\ell(t,z)=(-1)^t\chi_{\Delta v}(z)\).
* Otherwise put \(J=1\), with no character condition.

Now define the finite tuple group \(\mathcal Q_{u,n,d}\) by

\[
(b_1,\ldots,b_n,\sigma,t,z),
\]

where \(b_i\in\mathbb Z/d\mathbb Z\), \(\sigma\in H\), and
\((t,z)\in\mathcal T\), subject to

\[
\begin{aligned}
\sum_i b_i&\equiv gh't+s\frac{z-1}{2}\pmod d,\\
\operatorname{sgn}(\sigma)&=\ell(t,z)\quad\text{if }J=2.
\end{aligned}
\tag{8}
\]

Every \(z\in U_{2d}\) is odd, so \((z-1)/2\) is well defined
modulo \(d\).

**Theorem 1.** For every \(n\ge4\), the exact Galois group of
\(f_{u,n}(X^d)\) is the image of \(\mathcal Q_{u,n,d}\) under

\[
(i,j)\longmapsto(\sigma(i),zj+b_i),
\qquad 1\le i\le n,\quad j\in\mathbb Z/d\mathbb Z.
\tag{9}
\]

This gives the group as an explicit subgroup of \(S_{nd}\),
including its arithmetic extension structure. Its order is

\[
\boxed{|G_{u,n,d}|=
\frac{|H|d^{n-1}e\varphi(2d)}{\varepsilon J\kappa}.}
\tag{10}
\]

The number \(\kappa\) is the following explicit one-or-two test.
If \(d\) is odd, \(\kappa=1\). If \(d\) is even and \(s=0\),
the only possible extra kernel element is

\[
b_i=0\ (1\le i\le n),\quad\sigma=1,\quad t=0,\quad z=1+d.
\tag{11}
\]

If \(d\) is even and \(s=1\), such an element is possible only
when \(e\) is even, and its only possible tuple is

\[
b_i=0\ (1\le i\le n),\quad\sigma=1,\quad t=e/2,\quad z=1+d.
\tag{12}
\]

Put \(\kappa=2\) precisely when the applicable tuple belongs to
\(\mathcal Q_{u,n,d}\), using (7) and (8). Otherwise put
\(\kappa=1\). Thus every parameter has an exact elementary answer,
with no unspecified field intersection.

The use of \(M=2d\) treats positive and negative norms uniformly.
The kernel of order \(\kappa\) measures the possible enlargement
of the splitting field caused by adjoining \(\mu_{2d}\).

## 2. Why the full radical kernel is known

Let \(L\) split \(f_{u,n}\), with roots \(x_i\). Fix a multiple \(M\)
of \(d\) for this step alone, and set
\[
E=L\operatorname{Spl}_{\mathbb Q}(X^d-\lambda)\mathbb Q(\mu_M).
\]
We will use the [augmentation argument](taylor-signed-norm-groups.html#augmentation-descent)
to prove
\[
\operatorname{Gal}\bigl(E(x_i^{1/d}:1\le i\le n)/E\bigr)
=\{(b_i)\in(\mathbb Z/d\mathbb Z)^n:\textstyle\sum_i b_i=0\}.
\tag{13}
\]
For every prime \(p\), write
\[
N_p=\operatorname{Gal}\bigl(L(\mu_p,x_i^{1/p}:1\le i\le n)/L(\mu_p)\bigr)
\subseteq\mathbb F_p^n.
\]
It suffices that \(N_p\) contain one nonconstant vector for each \(p\).
The reason is that the conjugation action of \(H\) permutes coordinates
up to a nonzero scalar. When \(H=S_n\), subtracting a transposition
conjugate in the permutation action produces a nonzero coordinate
difference. When \(H=A_n\) and \(n\ge5\), first take a difference with
a three-cycle to obtain a nonzero vector supported on at most three
coordinates. A three-cycle through one nonzero coordinate and two
outside the support then produces a coordinate difference. In both
cases all differences follow by conjugation.

The augmentation argument requires that \(A_n\) lift while fixing
the rational-binomial and cyclotomic extension. For \(n\ge5\)
this follows from perfectness. For \(n=4\) all the groups are \(S_4\)
and the extra \(S_3\)-quotient obstruction is absent. In fact
\[
\Delta\equiv 3(2u+5)(2u+9)=3\big((2u+7)^2-4\big)
   \pmod{\mathbb Q^{\times2}}.
\]
Equality to the square class \(-3\) would force
\(4-(2u+7)^2\) to be a positive rational square. Since \(2u+7\)
is odd this would require \(3\) to be a square.
Thus also for the quartics the even permutations lift while fixing
the auxiliary extension. The sum-zero subspace has zero coinvariants
under \(A_n\) because all ordered differences coincide there and a
triangle gives \(a+a=a\). Hence it survives in the kernel over \(E\).
The norm is a \(p\)-th power there for all \(p\mid d\), so the
surviving kernel is precisely the sum-zero subspace. Reduction of
a relation modulo \(p\mid d\), subtraction of a diagonal norm
relation, and division by \(p\) give a relation modulo \(d/p\)
because \(\mu_d\subseteq E\). Induction proves (13).

## 3. Local witnesses for every prime exponent {#local-witnesses}

For \(n\ge94\), Nagura's theorem gives \(n<q<6n/5\).
Writing \(a=2u+1\), the integer \(j=(q-a)/2\) lies strictly
between zero and \(n\) for every \(-35\le a\le91\).
The [local Laguerre argument](laguerre-third-quarter-groups.html#laguerre-tame-prime) gives a Newton edge of width \(j\)
and height one. The remaining roots have distinct nonzero reductions. Indeed,
after reducing the parameter to \(-j\), the polynomial is \(Y^j\)
times a Laguerre polynomial at positive integral parameter \(j\),
and its differential equation excludes a nonzero multiple root because
\(q>n\). The tame splitting ramification index is \(j\).
The normalized root valuation vector has \(j\) entries one and
the remaining entries zero, so it is nonconstant modulo every prime
exponent simultaneously.

To see why the vector lies in \(N_p\), apply the valuation to the
subgroup generated by the roots in
\(L(\mu_p)^\times/L(\mu_p)^{\times p}\). Kummer duality identifies
the resulting linear functional with a kernel element. The extra
ramification from adjoining \(\mu_p\) divides \(p-1\), so the
valuation vector stays nonconstant modulo \(p\).

Among the 5,696 pairs with \(5\le n\le93\), the exact
table `half_band_packet_candidates.json` gives such a place for 5,583. The remaining 113, all
negative-parameter cases with \(n\le38\), have mixed Newton
polygons whose extreme slope difference has numerator one or four.
Since splitting ramification divides \(n!\), this excludes every
prime exponent \(p>n\). For the remaining primes \(p\le n\),
exactly 887 Frobenius certificates prove the required nonconstant
Kummer vector.

Each certificate factors
\[
F_{u,n}(Z)=2^nf_{u,n}(Z/2)=
\sum_{j=0}^n(-1)^{n+j}\binom nj
\left(\prod_{k=j+1}^n(2k+2u+1)\right)Z^j
\]
at a prime \(q\equiv1\pmod p\). If \(g\) is an irreducible
factor of degree \(f\) and \(D\) is the least common multiple
of all factor degrees, the phase of \(\operatorname{Frob}^D\)
on a \(p\)-th root of the corresponding original root is

\[
\left((-1)^f g(0)2^{-f}\right)^{(q-1)D/(pf)}\pmod q.
\tag{14}
\]

This follows by applying the [Frobenius norm formula](positive-root-radical-groups.html#relation-witnesses) with \(c=2\). The factor \(2^{-f}\) converts from the integral variable \(Z\)
to the actual Laguerre root. At every certificate the phases are not
all equal. The independent checker `verify_half_band_radical_certificates.py` recomputes all
irreducible factors by Frobenius powers and gcds, their product,
squarefreeness, exact phase values, all Newton hulls, and exact
coverage. The largest certificate prime is 373. There are 3,376 factor
records. The mixed slopes and Frobenius test together cover every prime exponent.

### Quartics

For 62 parameters, `quartic_radical_certificates.json` gives an odd prime
\(q>4\) and an interior index \(1\le j\le3\) such that
\(v_q(2j+2u+1)=1\). The same Newton polygon argument gives a normalized valuation vector with \(j\) entries one and
\(4-j\) entries zero. It is nonconstant modulo every prime, so Section 2 gives all coordinate differences for every \(p\).

The only parameters without such a prime are \(u=-3,-2\). Their lower
Newton hulls at \(q=3\) are, respectively,
\[
\begin{array}{c|c|c}
u&\text{vertices}&\text{slopes}\\\hline
-3&(0,2),(1,1),(4,0)&-1,-1/3\\
-2&(0,1),(3,0),(4,0)&-1/3,0.
\end{array}
\tag{15}
\]
Since the local splitting ramification index divides \(24\), either
mixed hull supplies a nonconstant normalized valuation modulo every
prime \(p>4\). Only the two prime exponents \(p=2,3\) remain.

All four remaining certificates use \(q=7\). In the following table,
factors are those of \(F_{u,4}\) over \(\mathbb F_7\). The symbols are the
Frobenius phases
\[
s_g=\left((-1)^{\deg g}g(0)2^{-\deg g}\right)^{(7-1)D/(p\deg g)},
\quad D=\operatorname{lcm}_g\deg g.
\tag{16}
\]

| \(u\) | Factorization of \(F_{u,4}\bmod7\) | \(D\) | Symbols for \(p=2\) | Symbols for \(p=3\) |
|---|---|---:|---|---|
| \(-3\) | \((Z+1)(Z+6)(Z^2+2Z+5)\) | 2 | \(1,1,6\) | \(4,4,2\) |
| \(-2\) | \((Z+3)(Z^3+5Z^2+5Z+2)\) | 3 | \(1,6\) | \(1,4\) |

The factors are distinct and irreducible. The phase formula includes the factor
\(2^{-\deg g}\) because the roots of \(F_{u,4}\) are twice the actual Laguerre
roots. An unramified Frobenius raised to \(D\) fixes all original roots
and all \(p\)-th roots of unity, and acts on their chosen \(p\)-th roots
by these symbols. The unequal symbols therefore give a nonconstant
vector in \(N_p\), proving the required nonconstancy in the four remaining cases.

The independent standard-library program
`verify_quartic_radical_certificates.py` verifies all 62 packets, both
complete Newton hulls, all four Frobenius witnesses, all ten factor
records, and exact coverage of the 64 parameters.

## 4. The arithmetic quotient and proof of the explicit group

Take \(M=2d\). With \(C=\mathbb Q(\mu_{2d})\),
\(\theta=v^{1/e}>0\), the rational-binomial field is \(K=C(\theta)\).
Indeed \(\zeta_{2d}^s\theta^{h'}\) is a \(d\)-th root of \(\lambda\),
and \((h',e)=1\) gives the converse. The [signed-norm calculation](taylor-signed-norm-groups.html#signed-norm-proof)
now applies to (13). Explicitly its rational radical has degree
\(e/\varepsilon\) over \(C\), and its maximal abelian subfield is
\(C\) for odd \(e\) and \(C(\sqrt v)\) for even \(e\).
The intersection with \(L\) has degree \(J\) by Section 2 and the
quadratic conductor criterion. Hence
\[
[LK:\mathbb Q]=|H|e\varphi(2d)/(\varepsilon J).
\]
Choose the radicals \(\beta_i^d=x_i\) so that
\(\prod_i\beta_i=\zeta_{2d}^s\theta^{h'}\). Applying an automorphism
to this equality gives exactly (8) for
\(\beta_i\mapsto\zeta_d^{b_i}\beta_{\sigma(i)}\).
Equation (13) supplies the \(d^{n-1}\) possible translation vectors
with this sum. This proves surjectivity onto the tuples, and the root
action is (9).

To pass from the enlarged field to the original roots, a trivial
permutation requires \(\sigma=1\), all \(b_i=0\) and
\(z\equiv1\bmod d\). The only possible nonidentity residue
\(z=1+d\bmod 2d\) is a unit only when \(d\) is even. Since
\(gh'=h\), the first congruence in (8) then forces \(t=0\bmod e\)
when \(s=0\). When \(s=1\) it requires \(e\) even and
\(t=e/2\bmod e\). Testing membership exactly as in (11)–(12)
gives the kernel size \(\kappa\) and proves (10).

## 5. The norm classification and irreducibility

The rational norm is explicitly \(2^{-n}\) times a product of
\(n\) consecutive odd numbers starting at \(2u+3\). [The factorization proof](half-integral-laguerre-powers.html#half-integral-laguerre-powers-theorem) uses Bertrand's theorem in the infinite ranges and exact
factor valuations in the finite remainder to show that its valuation
gcd is \(h=1\) except at \(u=-k,n=2k-2\), when it is \(h=2\)
and (5) holds. The independent check in `verify_half_band_norms.py` covers
\(4\le n\le93\) for every shape. For \(n\ge94\) the prime in Section 3 already gives a valuation one.

For an irreducible original polynomial with \(h=1\), power irreducibility follows immediately
from a norm argument. If \(\beta^d=x\) is a root and
\(t=[\mathbb Q(\beta):\mathbb Q(x)]\), then
\(N(\beta)^d=\lambda^t\). Primitive valuations imply \(d\mid t\),
while \(t\le d\), so equality holds. When \(h=2\) the already
established square-composition irreducibility excludes a square in
the root field. Every odd prime power is excluded by the norm, and
a positive real root excludes Capelli's exceptional negative fourth
power. Existence of a positive root in the \(h=2\) cases follows
from the exact positive-weight Laguerre integral in the existing proof.
Thus the complete irreducibility assertion, including (2), is unchanged
and all its cases are included in the group theorem.

## 6. Degrees one, two and three

The [low-degree proof](laguerre-half-integral-boundaries.html)
uses the original root fields, of splitting degree at most six,
followed by one square test in their cyclotomic compositum for each
candidate relation. Its lattice congruences determine the simultaneous
action on both factors of (2). In this case the root product of the
quadratic factor is \(1035/4\), of valuation one at five. The rational
root \(15/2\) has valuation \(-1\) at two. Thus each factor stays
irreducible for all \(d\).

## 7. Sources and proof dependencies

The unpowered group results come from the first two references below.

* S. Laishram, S. G. Nair and T. N. Shorey, *Irreducibility of extensions of Laguerre polynomials*, Theorem 2, [author version](https://arxiv.org/pdf/1901.01072), published in Functiones et Approximatio Commentarii Mathematici 62 (2020), 143–164.
* The same authors, *On the Galois group of Generalised Laguerre Polynomials II*, Theorem 1.1, [Hardy–Ramanujan Journal 42 (2019), 26–30](https://hrj.episciences.org/6457/pdf). Its twelve alternating exceptions agree exactly with (3).
* S. G. Nair and T. N. Shorey, [Acta Arithmetica 184 (2018), 363–383](https://doi.org/10.4064/aa170726-7-8), prove the square-composition input for \(-18\le u\le-2\). For \(-1\le u\le45\), see the discussion preceding Theorem 2 of the first reference, including Schur’s two shapes and the [positive-index result](https://doi.org/10.1016/j.jnt.2015.08.004).
* J. Nagura, *On the interval containing at least one prime number*, Proceedings of the Japan Academy 28 (1952), 177–181, [article](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_pdf).

The finite inputs for the radical witnesses are `half_band_packet_candidates.json`, `half_band_radical_certificates.json` and `quartic_radical_certificates.json`. The [certificate guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications) gives the replay commands.
