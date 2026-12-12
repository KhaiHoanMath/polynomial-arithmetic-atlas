# Taylor sections, local cycles and Kummer characters

<span id="taylor-local-and-radical-tests-theorem"></span>

The local tests here serve two purposes. A factorization or a pair of tame
cycles restricts the permutation group of the roots. An integral valuation
or a residue-field norm also controls the action after extracting roots.
The second use requires the actual ramification index in the splitting
field.

## 1. Translation, discriminant and the two local factors {#taylor-translation}

For \(s\in\mathbb Q\setminus\mathbb Z\), \(n\ge1\), put
\[
 B_{s,n}(Y)=\sum_{j=0}^n c_jY^j,\qquad c_j=\frac{(s)_j}{j!},\qquad
 (s)_j=\prod_{r=0}^{j-1}(s+r).
\]
The empty product is one. The monic normalization \(f=B_{s,n}/c_n\)
has root product and discriminant
\[
 \lambda=\frac{(-1)^n}{c_n},\qquad
 \Delta=(-1)^{n(n-1)/2}\frac{s(n+s)^{n-1}}{c_n^n}.
 \tag{1}
\]
Indeed the coefficient recurrence gives
\[
 (1-Y)B_{s,n}'(Y)-s B_{s,n}(Y)=-(n+s)c_nY^n .
\]
Also \(\sum_{k=0}^r(t)_k/k!=(t+1)_r/r!\) by induction. Thus
\(f(1)=(n+s)/s\). Multiplying \(f'(x_i)=-(n+s)x_i^n/(1-x_i)\)
over the roots proves (1), in particular separability. Applying the
same sum identity to each coefficient of the translate gives
\[
 B_{s,n}(1+Z)=
 \frac{(s)_{n+1}}{n!}\sum_{k=0}^n\binom nk\frac{Z^k}{s+k}.
 \tag{2}
\]
For example, the coefficient on the left is
\((s)_k(s+k+1)_{n-k}/(k!(n-k)!)\).
Reversing the sum in (2) also gives
\[
 B_{s,n}(X)=(1-X)^n
 B_{-s-n,n}\!\left(\frac{X}{X-1}\right).
 \tag{3}
\]

Write \(s=a/b\) in lowest terms. Suppose a prime \(q>n\) divides
\(a+bj\) exactly once with \(0<j<n\). Then \(q\nmid b\), and no other
term with index in \([0,n]\) is divisible by \(q\). Formula (2) has
Newton polygon
\[
 (0,1)\longrightarrow(j,0)\longrightarrow(n,1).
\]
Each edge has height one. The roots along that edge have valuation with
denominator its width, so they form a single totally ramified local factor.
The widths \(j,n-j\) are prime to \(q\). Over the maximal unramified
extension the factors still have those degrees, and tame inertia acts by
a generator of type \((j)(n-j)\). Faithfulness gives ramification index
\(\operatorname{lcm}(j,n-j)\) in the local splitting field.

On the original roots \(x_i=1+Z_i\), the valuations with \(v_q(q)=1\)
are zero on the \(j\) roots near one, and \(-1/(n-j)\) on the pole
roots. Thus the **integral** valuation vector in the splitting field is
a permutation of
\[
 \left(0^j,\ \left(-\frac{j}{\gcd(j,n)}\right)^{n-j}\right).
 \tag{4}
\]
Superscripts here indicate repetition. We also have \(v_q(\lambda)=-1\).
Consequently, a list of such places with
\(\gcd_j(j/\gcd(j,n))=1\) supplies unequal-coordinate characters at every
prime exponent, by the next section.

## 2. Valuations and Frobenius phases {#frobenius-phases}

Let \(x_i\ne0\) be the roots of a monic separable rational polynomial, with
splitting field \(L\). For a prime \(p\) the radical kernel
\[
 N_p=\operatorname{Gal}(L(\mu_p,x_i^{1/p}:i)/L(\mu_p))
       \subseteq\mathbb F_p^n
\]
is the annihilator of all relations among the \(x_i\) modulo \(p\)-th
powers in \(L(\mu_p)\). This is the finite Kummer pairing. An integral
valuation on \(L(\mu_p)\) kills \(p\)-th powers modulo \(p\), so its vector
belongs to \(N_p\). A normalized valuation on \(L\) changes by a factor
dividing \(p-1\) when extended and normalized on \(L(\mu_p)\). Thus
unequal coordinates modulo \(p\) remain unequal.

A second test works at a prime \(q\equiv1\pmod p\) where the monic
polynomial is integral and reduces to a squarefree product of distinct
monic irreducibles \(g_\nu\) with nonzero constant terms. Write
\[
 r_\nu=\deg g_\nu,\qquad D=\operatorname{lcm}_\nu r_\nu,\qquad
 R_\nu=(-1)^{r_\nu}g_\nu(0).
\]
The composition with \(X^p\) is squarefree modulo \(q\), since
\(q\ne p\) and all the reduced roots are nonzero. Thus the splitting
field including the radicals is unramified there. The \(D\)-th power
of Frobenius fixes the original roots and \(\mu_p\).
On the \(p\)-th root of any root in the factor \(g_\nu\) its multiplier
reduces to
\[
 s_\nu=R_\nu^{(q-1)D/(p r_\nu)}\pmod q.
 \tag{5}
\]
In fact if the seed root reduces to \(y\), the multiplier is
\(y^{(q^D-1)/p}\). The finite-field norm \(R_\nu=y^{(q^{r_\nu}-1)/(q-1)}\)
and \(1+q^{r_\nu}+\cdots+q^{D-r_\nu}\equiv D/r_\nu\pmod p\) give
(5). The reductions of the \(p\)-th roots of unity are distinct, so
unequal phases prove the required nonconstant vector.

## 3. A prime-interval lemma for the half-integral parameters {#odd-centre}

For a real \(P\ge2^{20}\) and **any odd integer** \(A\), let
\(\mathcal Q(P)\) be the primes in \((P+4,5P/4]\). Then
\[
 \gcd_{q\in\mathcal Q(P)}\left|\frac{A-q}{2}\right|=1.
 \tag{6}
\]
This permits \(A\) to vary with the truncation index.

For \(t\in\{1,3,4,5,7,11\}\), any reduced class \(b\bmod t\) and
\(x=5P/4\), [Ramaré and Rumely, Theorems 1 and 2, p. 398](https://ramare-olivier.github.io/Maths/rumely.pdf)
give
\[
 \vartheta(x;t,b)-\vartheta(P;t,b)\ge\frac{P}{5\varphi(t)} .
\]
Here \(\vartheta\) sums \(\log q\) over primes in the indicated class.
For \(x\le10^{10}\) the combined error at the two endpoints is at most
\(4.144\sqrt x<5\sqrt P\le P/(20\varphi(t))\), since
\(\sqrt P\ge1024\), \(\varphi(t)\le10\). For \(x\ge10^{10}\)
the maximum estimate up to \(x\) bounds it by
\(2(0.004560)x/\varphi(t)=0.0114P/\varphi(t)\). The maximum covers
the transition where \(P<10^{10}\le x\).

Removing at most two primes from \((P,P+4]\) gives
\[
 |\mathcal Q(P)|\ge\frac{P}{5\log(5P/4)}-2\ge\frac{P}{8\log P}.
\]
Indeed \(\log(5P/4)<1.02\log P\) and \(P/\log P>70000\) in this
range. Each reduced class just considered still has a prime, since the
corresponding count exceeds \(P/(75\log P)-2>0\).

If a prime \(\ell\) divides every integer in (6), the two classes modulo
four exclude \(\ell=2\). For odd \(\ell\) all the primes would be
congruent to \(A\bmod\ell\). This permits at most one prime if
\(\ell\mid A\). A different reduced class rules out \(\ell=3,5,7,11\)
otherwise. For \(13\le\ell\le\sqrt P\), apply
[Montgomery and Vaughan, Theorem 2, (1.10), p. 121](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)
to the interval of length \(P/4\). It gives
\[
 |\mathcal Q(P)|<
 \frac{P/2}{(\ell-1)\log(P/(4\ell))}
 \le\frac{5P}{48\log P}<\frac{P}{8\log P},
\]
since \(\log(P/(4\ell))\ge(2/5)\log P\).
For \(\ell>\sqrt P\), counting integers in the class gives instead
\(|\mathcal Q(P)|<\sqrt P/4+1<P/(8\log P)\). This proves (6).
The same estimates give a prime \(q\equiv1\pmod4\) in \(\mathcal Q(P)\)
whenever that extra condition is needed.

## 4. Exact groups for small rational seeds {#rational-seeds}

The following prescription is used at small indices where even a sign
or a nonprimitive rational norm can change the group. It applies to any
list \(x_1,\ldots,x_r\) of distinct nonzero seed roots stable under Galois,
with known splitting field \(L\) and permutation group \(H\).
An extra rational root may be included in the same list to compute a
joint field.

Set \(E=L(\zeta_d)\), \(w=\gcd(d,|\mu(L)|)\), \(h=d/w\).
Construct \(\Gamma=\operatorname{Gal}(E/\mathbb Q)\) by restricting
\(H\times U_d\) to pairs with matching actions on the intersection.
Here \(U_d=(\mathbb Z/d\mathbb Z)^\times\). For rational seeds take
\(U_d\). For quadratic and \(S_3\) fields the only possible nontrivial
intersection is the discriminant field. If its fundamental discriminant
\(D\) divides \(d\), impose
\(\operatorname{sgn}(\sigma)=(D/u)\) on \((\sigma,u)\). Otherwise
every pair is allowed. More generally, the assignments
\(x_i\mapsto x_{\sigma(i)}\), \(\zeta_d\mapsto\zeta_d^u\) can be tested
on the defining relations of a field tower, as in the
[seed-field construction](cubic-seed-radical-groups.html).

For every \(v\in\{0,\ldots,d-1\}^r\) form \(A_v=\prod_i x_i^{v_i}\).

1. Search for \(b\in L\) satisfying \(b^d=A_v^w\). Reject \(v\) if none exists.
2. Write \(A_v/b^h=\zeta_w^k\) with \(\zeta_w=\zeta_d^h\). Accept \(v\)
   precisely if \(b\zeta_d^k\) is a \(w\)-th power in \(E\).

By the [abelian radical lemma](cubic-seed-radical-groups.html#abelian-radicals)
applied to \(E/L\), success is equivalent to \(A_v\in E^{\times d}\),
independently of the choice of \(b\). When \(w\mid4\) the second test
requires at most two successive square roots. If \(w=4\), the field
contains \(i\), so either first square root gives the same answer.

**Denominators.** Choose \(D_0\ge1\) with every \(D_0 x_i\) integral.
One may clear the coefficients of the monic polynomial with roots \(x_i\).
Choose an integer \(B>1\) exceeding a Cauchy bound for all conjugates
of these roots. Every possible \(b\) satisfies
\[
 D_0^{rw}b\in\mathcal O_L,\qquad
 |\sigma(D_0^{rw}b)|<(D_0B)^{rw}
\]
at every embedding. The first assertion follows from
\(d\nu(b)=w\sum_i v_i\nu(x_i)\ge-wrd\,\nu(D_0)\)
for each finite valuation. The second follows from \(\sum_i v_i<rd\).
Enumerate monic integral polynomials of degree \(a\le[L:\mathbb Q]\)
whose coefficient at degree \(a-j\) has absolute value at most
\(\binom aj(D_0B)^{rwj}\). Factor over \(L\) and test each root
\(y\in L\) by setting \(b=y/D_0^{rw}\).
The minimal polynomial of every eligible \(y\) occurs, and the bounds
can be taken independent of \(d\), since \(w\le|\mu(L)|\).
This proves termination. The enumeration can be large.

**Permutations.** Let \(\mathcal R\subseteq(\mathbb Z/d\mathbb Z)^r\)
be the passing vectors and \(\Lambda\) their inverse image in
\(\mathbb Z^r\). Choose a lattice basis and a multiplicative map
\[
 \eta:\Lambda\longrightarrow E^\times,\qquad
 \eta(v)^d=A_v,\qquad \eta(de_i)=x_i.
\]
To construct it, take one \(d\)-th root in \(E\) on each basis vector,
using the tests above and reducing exponents modulo \(d\). Adjust them
by powers of \(\zeta_d\) to satisfy the last equations. The finite
congruences are consistent because arbitrary \(\beta_i^d=x_i\) over
an algebraic closure give such a map by the products \(\prod_i\beta_i^{v_i}\),
which lie in \(E\) on \(\Lambda\). Conversely every coherent choice
can be realized by changing the phases of the \(\beta_i\). The difference
of two choices is a character of \(\Lambda/d\mathbb Z^r\), and any
such character extends to \((\mathbb Z/d\mathbb Z)^r\) by Smith normal form.

For \(\tau=(\sigma,u)\in\Gamma\) define \((P_\sigma v)_{\sigma(i)}=v_i\)
and
\[
 \zeta_d^{q_\tau(v)}=\frac{\tau\eta(v)}{\eta(P_\sigma v)}.
\]
The exact group is
\[
 (i,j)\longmapsto(\sigma(i),uj+t_i),\qquad
 \sum_i v_it_i\equiv q_\tau(v)\pmod d
 \tag{7}
\]
for every basis vector \(v\) of \(\Lambda\). Its order is
\(|\Gamma|d^r/|\mathcal R|\). Indeed the congruences follow by acting
on the coherent products, every \(\tau\) extends by normality, and
the kernel is \(\mathcal R^\perp\) by Kummer duality. Ratios in any
one block recover \(\mu_d\), so the splitting field contains all of
\(E\) and the action is faithful. The orbits give the irreducible
factors, including the interactions between distinct seed factors.

## 5. The fixed half-integral progressions {#fixed-half-progressions}

For \(a\in\{-1,3,5\}\), \(s=a/2\) and \(n\ge4\), consider primes
\(q>n\) with \(1\le j=(q-a)/2<n\). They meet the hypotheses of
Section 1. There is always at least one such prime. Furthermore, the
gcd of \(j/\gcd(j,n)\) over these primes is one except in the following
five cases.

| \(a\) | \(n\) | Gcd | Remaining radical primes |
|---:|---:|---:|---:|
| \(-1\) | \(4\) | \(3\) | \(3\) |
| \(-1\) | \(5\) | \(4\) | \(2\) |
| \(-1\) | \(6\) | \(2\) | \(2\) |
| \(-1\) | \(7\) | \(6\) | \(2,3\) |
| \(3\) | \(5\) | \(2\) | \(2\) |

For \(n\ge2^{20}\) take \(P=n+100\), \(A=a\) in (6). All the
primes in that interval give proper indices, since \(q>a+2\) and
\(5(n+100)/4<2n+a-2\). The raw indices have gcd one, so their
normalized values do as well. Below that threshold, the exact sieve
`three_fixed_half_taylor_packet_bridge.cpp` and independent check
`verify_three_fixed_half_taylor_packet_bridge.py` examine all
\(3\,145\,716\) pairs. Starting with the first prime exceeding \(n\),
they update the gcd on the stated interval, stopping early only at
one. The result above uses \(7\,312\,361\) prime records. In all
five exceptions the gcd is positive, so an interior prime still gives
\(v_q(\lambda)=-1\).

The following are the complete supplementary Frobenius witnesses.
Entries in the last two columns correspond in order. They are obtained
by (5) on the **monic seed** in the original variable.

| \(a\) | \(n\) | \(p\) | \(q\) | Factor degrees | Phases |
|---:|---:|---:|---:|:--|:--|
| \(-1\) | \(4\) | \(3\) | \(31\) | \(1,1,2\) | \(25,5,25\) |
| \(-1\) | \(5\) | \(2\) | \(5\) | \(1,1,3\) | \(1,4,1\) |
| \(-1\) | \(6\) | \(2\) | \(17\) | \(1,2,3\) | \(1,16,1\) |
| \(-1\) | \(7\) | \(2\) | \(19\) | \(1,2,4\) | \(1,1,18\) |
| \(-1\) | \(7\) | \(3\) | \(7\) | \(1,2,4\) | \(2,2,4\) |
| \(3\) | \(5\) | \(2\) | \(17\) | \(1,4\) | \(1,16\) |

The checker `verify_three_fixed_half_taylor_radical_certificates.py`
reconstructs all seventeen factors, proves irreducibility over their
prime fields by Frobenius and gcd, checks the full products and
squarefreeness, and computes the displayed phases. Since each row has
unequal values, (4) and (5) together give an unequal-coordinate Kummer
vector at every prime. See the
[repository verification guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
for the finite inputs, including `verify_half_taylor_small_seed_certificates.py`
for the initial degrees. The applications are the
[square-root](taylor-square-root-power-groups.html),
[three-halves](taylor-three-halves-power-groups.html) and
[five-halves](taylor-five-halves-power-groups.html) sequences.
