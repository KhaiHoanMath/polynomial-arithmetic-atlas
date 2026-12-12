# Pasternack polynomials: exact groups for every input power

<span id="pasternack-complete-groups-theorem"></span>

## Complete statement

Let \(u\) be transcendental over \(\mathbb Q\), let \(n\ge2\), \(d\ge1\), and put \(m=\lfloor n/2\rfloor\), \(\varepsilon=n\bmod2\). Define

\[
F_n^u(X)={}_3F_2\!\left(\begin{matrix}-n,n+1,(X+u+1)/2\\1,u+1\end{matrix};1\right).
\]

For the entire power family

\[
\mathcal P_{n,d}(X,u)=\frac{F_n^u(X^d)}{X^{d\varepsilon}},
\]

the exact geometric group is

\[
\boxed{\operatorname{Gal}(\mathcal P_{n,d}/\mathbb C(u))
=C_{2d}\wr S_m,}
\tag{1}
\]

and the exact arithmetic group is

\[
\boxed{\operatorname{Gal}(\mathcal P_{n,d}/\mathbb Q(u))
=(C_{2d})^m\rtimes
\bigl(S_m\times(\mathbb Z/2d\mathbb Z)^\times\bigr).}
\tag{2}
\]

The symmetric group permutes the cyclic coordinates, and the cyclotomic factor acts by simultaneous multiplication on them. The splitting field has constant field exactly \(\mathbb Q(\zeta_{2d})\). In particular every residual is irreducible over both fields. The assertion includes \(m=1\) and \(d=1\); the residuals at \(n=0,1\) are units.

The degree of each residual is \(2dm\). For odd \(n\), the raw polynomial has exactly the factor \(X^d\) at zero and this irreducible residual. The degree-zero polynomial is \(1\), and the degree-one residual is a nonzero scalar. The parameter \(u\) remains transcendental.

The proof first establishes the base theorem in every degree, including its explicit finite bridge, and then obtains every input power from one simple folded zero. The base group argument uses Jones's cycle theorem, whose proof uses the classification of finite simple groups. The finite bridge is an exhaustive computation over a proved bounded remainder, rather than an extrapolation from examples.

## 1. Recurrence, moments, and real folded roots

The monic recurrence is

\[
H_{j+1}(X,u)=XH_j(X,u)+
\frac{j^2(j^2-u^2)}{4j^2-1}H_{j-1}(X,u),
\qquad H_0=1,\ H_1=X.
\]

It gives \(H_n=X^\varepsilon Q_m(X^2,u)\), with total degree \(n\), \(\varepsilon=n\bmod2\), \(m=\lfloor n/2\rfloor\).

The moment functional is defined by

\[
L_u(e^{tX})=\frac{\sinh(ut)}{u\sinh t}.
\]

All moments are polynomials in \(u^2\). For positive integers \(N\),

\[
L_N(f)=\frac1N\sum_{j=0}^{N-1}f(N-1-2j).
\]

Classical Gram/Hahn orthogonality on this grid therefore extends to the polynomial identity \(L_u(H_jH_k)=0\) for \(j\ne k\). The polynomial-identity step is valid because there are infinitely many integer parameters exceeding both degrees.

For \(|v|<1\), the transformed recurrence \(i^{-j}H_j(iY,v)\) has strictly positive orthogonality coefficients \(j^2(j^2-v^2)/(4j^2-1)\). Favard supplies a positive symmetric measure of infinite support. Uniqueness of the normalized polynomial functional identifies its moments with the transformed \(L_v\) moments. Pushing forward under \(Y\mapsto-Y^2\) gives a positive measure \(\rho_v\) on the nonpositive line with

\[
L_v(f(X^2))=\int f(Z)\,d\rho_v(Z).
\]

For positive nonintegral \(u=v+2k\), with \(-1<v<1\), \(v\ne0\), telescoping the hyperbolic sine gives the folded measure

\[
\mu_u=\frac2u\sum_{j=0}^{k-1}\delta_{(u-1-2j)^2}
+\frac vu\,\rho_v.
\]

If \(v>0\), this measure is positive. If \(v<0\), \(Z\mu_u\) is positive: both the atoms on the positive line and the sign-changed continuous part on the negative line have nonnegative weights. The support remains infinite.

In even degree, the folded polynomial is orthogonal to degrees through \(m-1\) for \(\mu_u\); in odd degree it is orthogonal to those degrees for \(Z\mu_u\). In the two sign-mismatched cases, multiplication of the measure by \(Z\) or \(Z^2\) leaves orthogonality through degree \(m-2\) for a positive measure. Therefore the polynomial is either ordinarily orthogonal or has the form \(P_m+cP_{m-1}\) with real \(c\). Strict interlacing of consecutive orthogonal polynomials proves that every such polynomial has \(m\) distinct real roots. The degree-one case is immediate.

At positive integers \(u=k\le n\), the recurrence coefficient at index \(k\) vanishes, giving

\[
H_n(X,k)=
\prod_{j=0}^{k-1}(X-(k-1-2j))\,T_{n-k}(X).
\]

The tail becomes an ordinary orthogonal polynomial after \(X=iY\), so its nonzero roots are simple and imaginary. The grid and tail can meet only at zero, and both contain zero exactly when \(n\) is even and \(k\) is odd. The multiplicity is then two. Folding turns that double zero into a simple zero, and removing the forced central factor handles odd degree. Thus all folded roots remain distinct for every positive integer parameter as well. For integers \(k>n\), the ordinary positive recurrence directly gives the same conclusion.

These arguments establish the simple-root assertion used by the Kummer step at every positive real parameter, including the eventual odd-degree constant zero.

## 2. Simple constant zeros and geometric irreducibility

In even degree the folded constant is

\[
Q_m(0,u)=\prod_{j=1}^{m}
\frac{(2j-1)^2((2j-1)^2-u^2)}
{4(2j-1)^2-1},
\]

so it has simple zeros at \(u=1,3,\ldots,2m-1\).

In odd degree its degree in \(u^2\) is at most \(m\). For \(1\le k\le n\), the integer-grid factorization gives its sign at \(u=k\) as \((-1)^{\lfloor k/2\rfloor}\). There is a zero in each interval \((2j-1,2j)\), \(1\le j\le m\). These give \(m\) distinct positive \(u^2\)-values, forcing the degree to be exactly \(m\) and every root to be simple.

The ordered folded roots vary analytically for positive \(u\), since they are all simple. Their signs can change only at the constant zeros already located. At each integer \(1\le k\le n\), the grid factorization gives exactly \(\lfloor k/2\rfloor\) strictly positive folded roots; in even degree and odd \(k\), there is also one zero. In even degree the zero at \(u=1\) is the largest folded root, and the count at \(u=2\) shows it is positive throughout \((1,2]\). The subsequent constant zeros occur only at the odd integers, and the consecutive integer counts increase by one at each such crossing. Thus the largest root remains positive for every \(u>1\). In odd degree the first crossing lies in \((1,2)\), and the count at \(u=2\) is one; subsequent crossings lie in \((3,4),(5,6),\ldots\), with the counts at their two endpoints increasing by one. All constant zeros have now been exhausted, so no further sign change occurs for \(u\ge n\). No positive root is lost, so the largest root stays positive for every \(u\ge2\). Its positive square root \(x(u)\) is therefore a single simple analytic root branch, and the integer-grid factorization gives

\[
x(k)=k-1\quad(2\le k\le n);
\qquad \lim_{u\downarrow1}x(u)=0
\quad(n\text{ even}).
\]

For \(R_n=H_n/X^\varepsilon\), the exact line identity is

\[
R_n(u-1,u)=
\frac{2^n}{\binom{2n}{n}}
\frac{\prod_{j=1}^{n}(u-j)}{(u-1)^\varepsilon}.
\]

Its \(n\) numerator roots follow from the grid identity. The leading homogeneous recurrence gives the coefficient \(2^n/\binom{2n}{n}\); substitution in the recurrence checks this coefficient for every \(n\).

An irreducible factor containing the simple branch cannot change along its connected parameter interval. It therefore meets the line \(X=u-1\) at \(n-\varepsilon\) distinct points, including the limiting point in even degree. A proper factor has smaller total degree, so its line restriction would vanish identically. This would force the line to divide \(R_n\), contradicting the nonzero line identity. Thus \(R_n\) is absolutely irreducible. In particular its action on opposite pairs is transitive.

Regularity follows from the simple rational split fiber at \(u=n\), by embedding the splitting field into \(\mathbb Q((u-n))\). This also permits arithmetic local cycles to be used in the geometric group.

## 3. Supported cycles from a coefficientwise reduction

Let \(q\) be prime with \(n<q\le2n\), and put \(s=q-1-n\). At the Gauss \(q\)-adic valuation of \(\mathbb Q(u)\),

\[
F_n^u(X)\equiv F_s^u(X)\pmod q.
\]

Indeed the factors \((-n)_j(n+1)_j\) reduce to \((s+1)_j(-s)_j\) for \(j\le s\), while for \(j>s\) the factor \((n+1)_j\) contains \(q\). The denominators are Gauss units, since \(q>n\), and the leading coefficient has valuation exactly one.

The reduced noncentral residual has degree \(s-\varepsilon\), the same parity correction as before. It is separable and nonzero at the origin: specializing \(u=s\) gives the distinct noncentral grid roots, and all needed denominators are units because \(2s<q\). For \(s=0\), it is a unit.

The reciprocal Newton polygon has one edge of height one and width

\[
n-s=2r,\qquad r=\frac{2n+1-q}{2}.
\]

The remaining roots lift simple residual roots. Since \(2r<q\), tame inertia is a supported \(2r\)-cycle on the original roots, inducing a supported \(r\)-cycle on the opposite pairs. This gives precisely the cycle claimed in the original proof.

## 4. Group theory and the unbounded prime argument

A cycle of length \(r\) excludes a block size \(b\) if \(r>b\) and \(b\nmid r\): either the cycle fixes all blocks and lies in one block, or every moved block lies wholly in its support, forcing \(b\mid r\). Thus cycles of lengths \(m-k\), with \(3\le k<m/2\) and \(\gcd(m,k_1,k_2,\ldots)=1\), imply primitivity. Jones's theorem then gives \(A_m\), because any such cycle fixes at least three points. An even cycle length gives an odd permutation, hence \(S_m\).

Put \(P=n+1+\varepsilon\). For \(P\ge2^{20}\), take primes

\[
P+4<q\le5P/4,\qquad k=(q-P)/2.
\]

Ramaré–Rumely, Theorems 1–2, printed page 398, give the following explicit bounds:

- for all the needed moduli, the common-endpoint maximum error below \(10^{10}\) is at most \(2.072\sqrt x\);
- for moduli at most 13 above \(10^{10}\), the common-endpoint maximum error is at most \(0.004560x/\varphi(t)\).

The maximum form explicitly covers intervals straddling the threshold. Applying the two endpoint errors gives

\[
\vartheta(5P/4;t,a)-\vartheta(P;t,a)
\ge \frac{P}{5\varphi(t)}
\]

for reduced residue classes and \(t\in\{1,3,4,5,7,11\}\). The numerical margins are valid: \(5\sqrt P\le P/(20\varphi(t))\) follows from \(\sqrt P\ge1024\) and \(\varphi(t)\le10\); the large-range error is \(0.0114P/\varphi(t)<P/(20\varphi(t))\).

After removing at most two primes in \((P,P+4]\), there remain at least \(P/(8\log P)\) primes. Each needed reduced small-modulus class remains nonempty. Modulo four this gives both parities of \(k\).

If a prime \(\ell\) divided all \(k\), the small-modulus classes exclude \(\ell=2,3,5,7,11\). If \(\ell\mid P\), every corresponding \(q\) would be divisible by \(\ell\), impossible. For \(13\le\ell\le\sqrt P\), the Montgomery–Vaughan interval Brun–Titchmarsh theorem gives

\[
|\mathcal Q|<
\frac{2(P/4)}{(\ell-1)\log(P/(4\ell))}
\le\frac{5P}{48\log P}
<\frac{P}{8\log P}.
\]

The logarithmic bound follows from \(\log(P/(4\ell))\ge(2/5)\log P\) at \(P\ge2^{20}\). For \(\ell>\sqrt P\), even the number of integers in the residue class is less than \(\sqrt P/4+1<P/(8\log P)\). Both contradict the lower count. Hence \(\gcd \mathcal K=1\); the block test and both parities prove \(S_m\) throughout the infinite range.

Primary sources:

- Ramaré–Rumely: https://ramare-olivier.github.io/Maths/rumely.pdf
- Montgomery–Vaughan, Theorem 2, equation (1.10), printed page 121: https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf
- Jones, Theorem 1.2 and Corollary 1.3: https://arxiv.org/pdf/1209.5169

The base argument does use Jones's classification theorem, whose proof invokes the classification of finite simple groups. This is an explicit dependency, not an unproved discriminant-simplicity assumption.

## 5. Exhaustive finite bridge and exceptions

The standard-library verifier sieves all needed integers, then treats every \(n\) with \(P<2^{20}\). It finds a prime witness \(k_1\) satisfying \(\gcd(k_1,m)=1\) and another \(k_2\) with \(m-k_2\) even, each with \(3\le k_i<m/2\). Thus one cycle excludes every proper block size and another supplies odd parity.

It verifies exactly 1,048,549 successes. The 24 exceptions are

\[
2,3,4,5,6,7,8,9,10,11,12,13,14,16,17,18,
19,20,24,25,27,28,30,57.
\]

For pair degree one or two, transitivity suffices. At \(n=6\), the cubic specialization has nonsquare discriminant

\[
2^{14}\cdot3\cdot7^2\cdot764783,
\]

whose 3-adic valuation is one. This supplies a transposition to the transitive generic cubic group. At \(n=9\), cycles of lengths three and four force \(S_4\). Every other exception has the following explicit cycle certificate:

| Degree \(n\) | Pair degree \(m\) | Cycle lengths |
|---|---:|---|
| 7 | 3 | 2 |
| 8 | 4 | 3, 2 |
| 10 | 5 | 2 |
| 11 | 5 | 2 |
| 12 | 6 | 6, 4, 3 |
| 13 | 6 | 5, 2 |
| 14 | 7 | 6, 3 |
| 16 | 8 | 7, 2 |
| 17 | 8 | 6, 3, 2 |
| 18 | 9 | 7, 4, 3 |
| 19 | 9 | 8, 5 |
| 20 | 10 | 9, 2 |
| 24 | 12 | 10, 9, 3 |
| 25 | 12 | 11, 2 |
| 27 | 13 | 12, 7 |
| 28 | 14 | 13, 2 |
| 30 | 15 | 12, 10, 7 |
| 57 | 28 | 27, 3, 28 |

Each listed length \(r\) comes from the explicit prime \(q=2n+1-2r\), which satisfies \(n<q\le2n\). The verifier checks primality, every possible proper block divisor, a transposition or an applicable prime cycle, and an even cycle length. For instance at \(n=24\), the 3-cycle excludes block size two, the 10-cycle excludes block sizes three and six, and the 9-cycle excludes block size four. The 3-cycle then invokes Jordan, and the 10-cycle supplies odd parity.

The code explicitly includes the last even degree below the cutoff; its assertion is \(n=2^{20}-2=1,048,574\). No finite endpoint is omitted. The complete replay is recorded with the certificates. Its prime-witness SHA-256 is `d3cddc14ecbf700c594ee357c5323a55f5c4f0648c601ac88e39fa61c7226b05`. The executable dependency is `scripts/research_pasternack_fifth.py`, using only the Python standard library.

## 6. The full cyclic kernel for every \(d\)

Put \(r=2d\). Up to a nonzero scalar in the base field, the desired residual is exactly

\[
Q_m(X^r,u).
\]

Let its folded roots be \(\alpha_1,\ldots,\alpha_m\). Work first over \(\mathbb C(u)\), and let \(L\) be the splitting field of \(Q_m\). Its group is \(S_m\).

Choose \(u_0=1\) in even degree and the simple zero in \((1,2)\) in odd degree. All folded roots are distinct at \(u_0\), so the base splitting field is unramified there. At a place above it, number the roots so that \(\alpha_1(u_0)=0\). The constant term has a simple zero, giving

\[
v(\alpha_1)=1,\qquad v(\alpha_i)=0\quad(i>1).
\tag{8}
\]

In the corresponding complete local field, adjoining the \(r\)-th roots of the units \(\alpha_i\), \(i>1\), is unramified; over the algebraically closed residue field these unit roots already Hensel-lift. The polynomial \(X^r-\alpha_1\) is Eisenstein, and, because all \(r\)-th roots of unity are present, its splitting extension has cyclic inertia of order \(r\). This inertia rotates one root block and fixes every other block.

The full group of \(Q_m(X^r,u)\) lies in \(C_r\wr S_m\) and maps onto \(S_m\). Conjugating the single coordinate rotation by lifts of \(S_m\) yields all \(m\) coordinate rotations. Hence the kernel is \(C_r^m\), proving (1). This argument works for every positive integer \(r\), including composite \(r\).

## 7. Arithmetic constants and the whole arithmetic group

At \(u=n\), the integer-grid factorization in Section 1 gives a completely split simple rational fiber of the base residual. Its folded roots are distinct nonzero rational squares. Hensel lifting embeds the folded splitting field \(L_{\mathbb Q}\) into \(\mathbb Q((u-n))\), proving regularity directly.

Set \(K=\mathbb Q(\zeta_r)\). Then

\[
[L_{\mathbb Q}K:\mathbb Q(u)]=m!\varphi(r).
\]

The geometric extension obtained by adjoining all \(r\)-th roots of the \(\alpha_i\) has degree \(r^m\), while the arithmetic radical extension over \(L_{\mathbb Q}K\) has degree at most \(r^m\). Therefore its degree is exactly \(r^m\). The splitting field contains \(\zeta_r\), since the ratio of two roots in one nonzero block is a primitive \(r\)-th root of unity.

Every automorphism acts as

\[
\zeta_r\longmapsto\zeta_r^a,\qquad
\beta_i\longmapsto\zeta_r^{c_i}\beta_{\sigma(i)},
\quad \beta_i^r=\alpha_i,
\]

with \(a\in(\mathbb Z/r\mathbb Z)^\times\), \(\sigma\in S_m\), and \(c_i\in\mathbb Z/r\mathbb Z\). This is an embedding into the group in (2), whose order equals the computed field degree \(r^m m!\varphi(r)\). Equality follows. The ratio of the arithmetic and geometric degrees is \(\varphi(r)\), so no constants beyond \(K\) occur.

The geometric wreath product acts transitively on the \(rm\) roots, proving irreducibility. Equations (1)–(2) and the constant-field assertion are established throughout the stated family.

## Sources and executable proof dependency

- NIST DLMF §18.20 and §18.22 give the classical Hahn definitions and recurrences underlying the monic normalization: <https://dlmf.nist.gov/18.20>, <https://dlmf.nist.gov/18.22>.
- G. A. Jones, *Primitive permutation groups containing a cycle*, Theorem 1.2 and Corollary 1.3: <https://arxiv.org/pdf/1209.5169>.
- O. Ramaré and R. Rumely, *Primes in arithmetic progressions*, Mathematics of Computation **65** (1996), 397–425, Theorems 1–2: <https://ramare-olivier.github.io/Maths/rumely.pdf>.
- H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika **20** (1973), 119–134, Theorem 2, equation (1.10): <https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf>.
- The standard-library program `scripts/research_pasternack_fifth.py` proves the complete finite prime bridge and checks all explicitly exceptional group arguments. The 68 normalization and orthogonality checks are supplementary diagnostics; the infinite identities and real-root arguments are proved above.

The real-branch argument and finite bridge are the Atlas's all-degree Pasternack proof. The complete argument is included here so the base theorem, every input power, the forced factor, and the exact arithmetic constants are available in one family chapter.
