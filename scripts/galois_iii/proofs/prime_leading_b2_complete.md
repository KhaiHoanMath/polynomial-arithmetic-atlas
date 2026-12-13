# Exact groups for seven prime-leading families and all their powers

Research continuation, 13 December 2026 (Asia/Shanghai).

This note concerns the seven primes
\[
                         p\in\{3,5,7,11,13,17,19\}.
 \tag{0}
\]
It does not claim a classification for arbitrary prime \(p\) or for
other values of the shape parameter \(b\). In the Atlas notation these
are the complete families \(A_{n,p,2}\). The prime-three case includes
the ordinary Stern offset-eleven family.

## 1. The complete formulas

For \(n\ge2\) put
\[
 A_{n,p}(X)=pX^n+(p+2)\sum_{j=2}^{n-1}X^j+(p+1)X+1,
 \qquad \delta=[2\mid n],\qquad D=n-\delta,
\]
\[
 R_{n,p}(X)=A_{n,p}(X)/(X+1)^\delta,\qquad
 f_{n,p}(Y)=Y^D R_{n,p}(1/Y).
\]
The sum is empty when \(n=2\). The residual degree \(D\) is odd.
Define
\[
 \begin{split}
 J_{n,p}(Y)&=Y^{n+1}+pY^n+Y^{n-1}-2Y-p,\\
 C_{n,p}(Y)&=2nY^3+p(3n-1)Y^2+
                  ((p^2+2)n-4)Y+p(n-1).
 \end{split}
\]
The following explicit integer is the discriminant of \(f_{n,p}\):
\[
 \boxed{\Delta_{n,p}=
 \frac{(-1)^{n(n+1)/2}4^\delta\operatorname{Res}(C_{n,p},J_{n,p})}
 {p(p^2-4)((p+2)n-2)^2((p-2)n+2)^{2\delta}}.}
 \tag{1}
\]
The resultant in the numerator can be evaluated by a \(3\)-by-\(3\)
companion-matrix determinant.

**Theorem 1.** For every prime in (0) and every \(n\ge2\),
\[
 \operatorname{Gal}(f_{n,p}/\mathbb Q)
   =\operatorname{Gal}(R_{n,p}/\mathbb Q)
   =G_{n,p}:=
 \begin{cases}
 A_D,&\Delta_{n,p}\text{ is an integer square},\\
 S_D,&\Delta_{n,p}\text{ is not an integer square}.
 \end{cases}
 \tag{2}
\]
The degree-one group is trivial. Thus (1)–(2) give a finite explicit
integer test for every index. They do not assert that the square branch
is empty.

Here is the full formula after every power substitution. It is useful to
include an arbitrary cyclotomic companion \(\mu_M\), where \(u\mid M\).
Take the root norm \(\nu=-p\). If \(\Delta_{n,p}\) is nonsquare, let
\[
 F=\mathbb Q(\sqrt{\Delta_{n,p}}),\qquad d=\operatorname{disc}(F);
\]
otherwise set \(F=\mathbb Q\). Set
\[
 q=\operatorname{disc}\mathbb Q(\sqrt{-p}),\qquad
 q'=\operatorname{disc}\mathbb Q(\sqrt{-p\Delta_{n,p}})
 \quad(F\ne\mathbb Q).
\]
The convention for a rational square is discriminant \(1\).
Let \(c=2\) if \(F\ne\mathbb Q\) and \(|d|\mid M\), and \(c=1\)
otherwise. Let \(\eta=1\) precisely when
\[
 |q|\mid M
 \quad\hbox{or}\quad
 \bigl(F\ne\mathbb Q\ \hbox{and}\ |q'|\mid M\bigr).
 \tag{3}
\]
Put \(\kappa=2\) when \(2\mid u\) and \(\eta=1\), and \(\kappa=1\)
otherwise. For \(\eta=1\), define
\[
 \rho(\sigma,h)=
 \begin{cases}
  \chi_q(h),&|q|\mid M,\\
  \operatorname{sgn}(\sigma)\chi_{q'}(h),
       &|q|\nmid M,\ |q'|\mid M.
 \end{cases}
\]
When both conditions hold the expressions agree on the base group below.

**Theorem 2.** Every \(R_{n,p}(X^u)\) is irreducible. The splitting
group of \(f_{n,p}(X^u)\), together with \(\mu_M\), is exactly
\[
 \boxed{\left\{(e,\sigma,h)\in
  (\mathbb Z/u)^D\rtimes
  \bigl(G_{n,p}\times(\mathbb Z/M)^\times\bigr):
 \begin{array}{ll}
  \operatorname{sgn}\sigma=\chi_d(h),&c=2,\\
  (-1)^{\sum_i e_i}=\rho(\sigma,h),&\kappa=2
 \end{array}\right\}.}
 \tag{4}
\]
Only the conditions indicated by \(c=2\) and \(\kappa=2\) are imposed.
The order is
\[
                 |G_{n,p}|\varphi(M)u^D/(c\kappa).
 \tag{5}
\]
On roots \(\beta_i\zeta_u^j\), with \(\beta_i^u=\alpha_i\), its action
is
\[
          (i,j)\longmapsto
          \bigl(\sigma(i),\,hj+e_{\sigma(i)}\bigr).
 \tag{6}
\]
Reciprocating the roots gives the action on \(R_{n,p}(X^u)\).
For that residual alone use \(M=u\). For the whole
\(A_{n,p}(X^u)\), use \(M=u\) if \(n\) is odd and \(M=2u\) if
\(n\) is even. In the latter case the additional roots are
\(\zeta_{2u}^{\,2j+1}\), and \(h\) acts by multiplication on their
exponents. This determines the complete common action, including the
intersection of the residual and cyclotomic splitting fields.

The second conductor in (3) is necessary. For \(p=7,n=3\),
\(\Delta=-4319=-7\cdot617\), so \(q=-7\) and \(q'=617\).
With \(u=2,M=1234\), the norm becomes square through the product
of the seed discriminant field and the quadratic field of conductor
617, although \(7\nmid M\). Here \(c=1,\kappa=2\), the order is
\(6\cdot616\cdot4=14784\), and the sign constraint is
\((-1)^{\sum e_i}=\operatorname{sgn}(\sigma)\chi_{617}(h)\).
Thus omitting the mixed quadratic intersection would give an incorrect
group order.

## 2. Irreducibility and root location

The following proof works for every odd prime \(p\), not merely (0).
One has
\[
 (X-1)A_{n,p}(X)=X^n(pX+2)-(X^2+pX+1).
 \tag{7}
\]
For \(z=e^{i\theta}\),
\[
 |pz+2|^2-|z^2+pz+1|^2=4\sin^2\theta.
 \tag{8}
\]
Replace the second term in (7) by a factor \(0\le t<1\) times itself.
Rouché gives all \(n+1\) roots strictly inside the unit disk, because
\(X^n(pX+2)\) has that property. Letting \(t\) increase to one puts
every root of (7) in the closed disk.

Equality in (8) occurs only at \(z=\pm1\). The root \(1\) is simple,
since \(A_{n,p}(1)=(p+2)n-2>0\). The root \(-1\) occurs precisely
when \(n\) is even and is then simple: the derivative of (7) there
is \(n(p-2)+2>0\). Thus every root of \(R_{n,p}\) has modulus less
than one.

Its leading coefficient is the prime \(p\), and its constant coefficient
is one. A proper integral factorization would have a nonconstant monic
factor. The roots of such a factor would all have modulus less than one,
contradicting its nonzero integral constant term. This also proves
irreducibility after any power substitution. Equivalently, the monic
reciprocal \(f_{n,p}\) has all roots of modulus greater than one,
constant coefficient \(p\), and root norm \(-p\).

## 3. A primitive cubic bounds every inertia action

Write \(P=Y^2+pY+1\). Direct differentiation gives
\[
 YP J_{n,p}'-\bigl((n-1)P+YP'\bigr)J_{n,p}=C_{n,p}.
 \tag{9}
\]
The coefficients of \(C_{n,p}\) have greatest common divisor one.
Indeed an odd common prime divisor of \(2n\) divides \(n\); the next
coefficient then forces it to divide \(p\), whereas the coefficient of
\(Y\) is \(-4\) modulo that prime. The prime two cannot divide both
\(p(3n-1)\) and \((p^2+2)n-4\).

At every rational prime, therefore,
\(\deg\gcd(\overline J_{n,p},\overline J_{n,p}')\le3\).
Since
\[
                  J_{n,p}=(Y-1)(Y+1)^\delta f_{n,p},
\]
partitioning the roots of \(f_{n,p}\) by equal reduction gives collision
deficit at most three. Every inertia group is supported on at most six
roots, including at wild primes. The finite inertia groups generate the
entire Galois group: the quotient fixed by their normal closure would
give an extension of \(\mathbb Q\) unramified at every finite prime,
which is trivial by Minkowski.

If a proper block system has block size \(h>1\), some inertia element
moves a block. It moves at least \(2h\) letters, so \(h\le3\).
Since \(D\) is odd, only \(h=3\) is possible.

## 4. Triple block fields and the first norm bound

Suppose \(D=3r\) and a system of triples exists. Let \(M_0\) be the
field fixed by the stabilizer of one triple, so \([M_0:\mathbb Q]=r\).
For the roots \(x,y,z\) in that triple set
\[
                  v=xyz,\qquad w=x+y+z-xyz+p.
 \tag{10}
\]
Both are algebraic integers in \(M_0\).

At a prime ramified in \(M_0\), nontrivial block inertia can only
exchange two triples. The deficit bound forces exactly three distinct
pairs of equal residues, one root from each triple in each pair.
Inertia on the exchanged six letters is the single simultaneous swap:
a proper nonempty subset of the three swaps would not preserve the
block system. Its image on the blocks has order two.

At two the cubic (9) reduces to \(Y\) or \(Y^2+1\), so it cannot
have the three distinct collision residues. Hence two is unramified
in \(M_0\). At every ramified odd prime the block action is a tame
transposition, giving discriminant exponent one.

The three collision residues are all the roots of \(\overline C_{n,p}\),
whose leading coefficient must therefore be nonzero. Their elementary
symmetric functions satisfy
\[
 e_1=-\frac{p(3n-1)}{2n},\qquad
 e_3=-\frac{p(n-1)}{2n},\qquad e_1-e_3+p=0.
\]
Thus a conjugate of \(w\) vanishes at the ramified prime, and
\[
                |\operatorname{disc}(M_0)|\le|N_{M_0/\mathbb Q}(w)|
 \tag{11}
\]
provided \(w\ne0\).

To check nonvanishing in the range used below, let \(v_j\) be its
triple-product conjugates. They all have modulus greater than one and
\(\prod_j|v_j|=p\). If \(w=0\), tracing (10), and writing \(a=p+1\)
for odd \(n\) or \(a=p\) for even \(n\), gives
\[
       \sum_j v_j=pr-a,\qquad
       \left|\sum_jv_j\right|\le r-1+p.
\]
Consequently \((p-1)r\le a+p-1\le2p\). This is impossible for
\(r\ge4\).

There is a particularly small harmonic majorant for (10). On the
three-dimensional unit torus put \(s=x+y+z\), \(v=xyz\). Then
\[
 |p+s-v|\le1+|p+s|
       \le p+1+\Re(s)+\frac{|s|^2}{2p}
       \le B_p+\Re(s),\qquad
 B_p=p+1+\frac9{2p}.
 \tag{12}
\]
The second inequality is the concavity bound for the square root.
The right-hand side is positive and harmonic in each variable.
Apply the subharmonic maximum principle to the simultaneous reversal
of the multi-affine polynomial \(p+x+y+z-xyz\). For \(|x|,|y|,|z|>1\)
it gives
\[
 |p+x+y+z-xyz|
 \le |xyz|\left(B_p+\Re(x^{-1}+y^{-1}+z^{-1})\right).
 \tag{13}
\]
For \(n\ge3\), the sum of the reciprocals of all roots of \(f_{n,p}\)
is \(-(p+2)/p\) when \(n\) is odd, and \(-2/p\) when \(n\) is even.
It is negative. Multiplying (13) over all triples and applying AM–GM
therefore gives
\[
               |\operatorname{disc}(M_0)|<pB_p^r.
 \tag{14}
\]

## 5. A second harmonic majorant for the larger primes

This refinement reduces the finite bridges for \(p=17,19\).
On the unit torus,
\[
 |s-v|^2\le10-2\Re(x^2+y^2+z^2).
 \tag{15}
\]
Writing \(x=e^{i\theta_1},y=e^{i\theta_2},z=e^{i\theta_3}\), the
difference between the two sides is
\(2\sum_{i<j}(\sin\theta_i-\sin\theta_j)^2\).
It follows that
\[
 |p+s-v|^2
 \le p^2+10+2p\Re(s-v)-2\Re(x^2+y^2+z^2).
\]
The right side is harmonic in each variable. Reverse all three
variables simultaneously and apply the subharmonic maximum principle
on the polydisk. For a triple of roots with product \(v_j\) one obtains
\[
 |w_j|^2\le |v_j|^2
 \left[p^2+10+2p\Re\!\sum_{\alpha\text{ in triple }j}\alpha^{-1}
       -2p\Re(v_j^{-1})
       -2\Re\!\sum_{\alpha\text{ in triple }j}\alpha^{-2}\right].
 \tag{16}
\]

Since \(|v_j|>1\), \(v+1\ne0\). Its nonzero integral norm gives
\[
 \prod_j|1+v_j^{-1}|\ge p^{-1}.
\]
The inequality
\(\log|1+z|\le\Re z+|z|^2/2\), together with \(|v_j^{-1}|<1\),
therefore implies
\[
               \sum_j\Re(v_j^{-1})\ge-r/2-\log p.
 \tag{17}
\]
The reciprocal Newton sums of \(f_{n,p}\) give
\[
             -2\sum_\alpha\alpha^{-2}
                       +2p\sum_\alpha\alpha^{-1}\le4
 \tag{18}
\]
for \(n\ge7\). (In fact the left side is negative.) Multiplying
(16), and applying AM–GM after (17)–(18), proves
\[
 |\operatorname{disc}(M_0)|
 \le p\left[p^2+p+10+\frac{2p\log p+4}{r}\right]^{r/2}.
 \tag{19}
\]

## 6. An explicit unconditional lower bound for the block field

For every number field of degree \(r\),
\[
 \boxed{\log|\operatorname{disc}(M_0)|/r
 \ge\gamma+\log(4\pi)
    -3\bigl((7\pi/2)\zeta(3)\bigr)^{1/3}r^{-2/3}
 >3.1082-7.1r^{-2/3}.}
 \tag{20}
\]
This follows from the classical explicit formula without a Riemann
hypothesis. Here is the calculation, including all positivity conditions.
In Odlyzko's survey, equations (2.3)–(2.4), choose
\[
 F_a(x)=\frac{e^{-a x^2}}{\cosh(x/2)},\qquad a>0.
\]
Its numerator is nonnegative, smooth, and has nonnegative Fourier
transform. The prime-ideal and zero terms of the explicit formula are
therefore nonnegative. The signature term is nonnegative because
\[
 \frac\pi2-\int_0^\infty\frac{1-F_a(x)}{2\cosh(x/2)}\,dx\ge0.
\]
Also
\[
 \int_0^\infty F_a(x)\cosh(x/2)\,dx=\frac{\sqrt\pi}{2\sqrt a},
\]
and, using \(1-e^{-a x^2}\le a x^2\),
\[
 \begin{split}
 I(a)&=\int_0^\infty\frac{1-F_a(x)}{2\sinh(x/2)}\,dx\\
 &=\log2+\int_0^\infty\frac{1-e^{-a x^2}}{\sinh x}\,dx\\
 &\le\log2+\frac72\zeta(3)a.
 \end{split}
\]
Indeed the integral at \(a=0\) is \(\log2\), and expansion of
\(1/\sinh x=2\sum_{j\ge0}e^{-(2j+1)x}\) gives
\(\int_0^\infty x^2/\sinh x\,dx=(7/2)\zeta(3)\).
Thus the explicit formula gives, with \(c=(7/2)\zeta(3)\),
\[
 \log|\operatorname{disc}(M_0)|/r
 \ge\gamma+\log(4\pi)-ca-\frac{2\sqrt\pi}{r\sqrt a}.
\]
Taking \(a=(\sqrt\pi/(cr))^{2/3}\) proves the first inequality
in (20). The rational bounds
\[
 \gamma+\log(4\pi)>3.1082,\qquad
 \pi<22/7,\qquad \zeta(3)<1.203
\]
give the second: \(27(7\pi/2)\zeta(3)<27\cdot11\cdot1.203<7.1^3\).

Comparison with (14), or (19) for the last two rows, gives:

| \(p\) | Norm bound | Excluded triple-field degrees \(r\ge R_p\) | Finite bridge \(2\le n\le N_p\) |
|---:|---:|---:|---:|
| 3 | \(B_p=11/2\) | \(27\) | \(170\) |
| 5 | \(B_p=69/10\) | \(27\) | \(170\) |
| 7 | \(B_p=121/14\) | \(27\) | \(170\) |
| 11 | \(B_p=273/22\) | \(64\) | \(192\) |
| 13 | \(B_p=373/26\) | \(125\) | \(375\) |
| 17 | squared bound (19) | \(216\) | \(648\) |
| 19 | squared bound (19) | \(512\) | \(1536\) |

For a fully rational check, the endpoints \(R_p=k^3\) make the
lower bound \(3.1082-7.1/k^2\). Use
\[
 \log B_p<1.705,\ 1.932,\ 2.157,\ 2.519,\ 2.664
\]
for the first five primes, and
\[
 \log p<1.099,\ 1.610,\ 1.946,\ 2.398,\ 2.565,\ 2.834,\ 2.945.
\]
For the last two primes, respectively, use
\[
 \log\left(316+\frac{34(2.834)+4}{216}\right)<5.758,
 \qquad
 \log\left(390+\frac{38(2.945)+4}{512}\right)<5.967.
\]
Every endpoint comparison is strict. The lower bound increases and the
corresponding upper bound decreases with \(r\), proving the entire
stated ranges. The accompanying verifier certifies all logarithmic
comparisons by rational Taylor bounds for the exponential. It proves
\(\zeta(3)<1.203\) by summing through ten and bounding the tail by
\(\int_{10}^{\infty}x^{-3}\,dx\). For the bound on \(\gamma\),
convexity of \(1/x\) and trapezoidal integration give
\(\gamma>H_{100}-\log100-1/200>0.5772\). Machin's arctangent
identity gives the indicated bounds on \(\pi\).

## 7. Alternating containment and exact finite certificates

For \(n>N_p\), Section 6 excludes the only possible nontrivial block
size, so the seed group is primitive. It has a nonidentity inertia
element of support at most six. Since \(D>169\), Babai's bound
\[
 \mu(G)>(\sqrt D-1)/2
 \quad\text{for a primitive group not containing }A_D
\]
forces \(A_D\subseteq G\).

For the finitely many remaining indices, the accompanying certificate
contains a squarefree modular reduction with a prime factor degree
\(D/2<\ell\le D-3\), whenever \(D\ge9\). Its Frobenius element
has a power that is a single \(\ell\)-cycle. That cycle forces
primitivity because both block size and block count would be less
than \(\ell\). Jordan's theorem then gives \(A_D\).

In degrees \(3,5,7\), the certificate gives exactly one even factor
degree, equal to two, and all other factor degrees odd. This supplies
a transposition in a transitive prime-degree group and gives \(S_D\).
The degree-one case is immediate. The replay program independently
checks the cycle certificates using Frobenius gcd identities, without
relying on the factorization output that found them.

This proves alternating containment at every index. The discriminant
character distinguishes the two possibilities, proving (2).

## 8. The constant-size discriminant formula

At a root of \(P=Y^2+pY+1\), \(J_{n,p}=-(2Y+p)\), hence
\(\operatorname{Res}(J_{n,p},P)=4-p^2\). Also the product of all
roots of \(J_{n,p}\) is \((-1)^np\). Taking resultants in (9)
gives
\[
 \operatorname{Res}(C_{n,p},J_{n,p})
 =(-1)^{n(n+1)/2}p(p^2-4)\operatorname{disc}(J_{n,p}).
\]
If \(n\) is odd, the latter discriminant is
\(((p+2)n-2)^2\Delta_{n,p}\). If \(n\) is even, use
\[
 f_{n,p}(1)=((p+2)n-2)/2,\qquad
 f_{n,p}(-1)=((p-2)n+2)/2
\]
to obtain
\[
 \operatorname{disc}(J_{n,p})
 =\frac{((p+2)n-2)^2((p-2)n+2)^2}{4}\Delta_{n,p}.
\]
This proves (1).

## 9. Why the radical formula applies at every index

The companion note *All radical powers of odd-degree prime-norm
polynomials* proves the full action (4) from either a good prime-norm
prime or the two-unramified-primes criterion in its Section 7.

For \(D\ge7\), reduce (9) modulo \(p\):
\[
           \overline C_{n,p}=2Y(nY^2+n-2).
\]
Zero is a simple root of \(\overline f_{n,p}\), because its constant
term has valuation one and its coefficient of \(Y\) is congruent to
two modulo \(p\). Away from zero, the cubic has at most two simple
roots. Consequently the repeated-root deficit of
\(\overline f_{n,p}\) is at most two, and at most four root letters
belong to repeated factors. For \(D\ge7\), there is another simple
factor besides \(Y\). Hensel factorization gives the two unramified
primes in the root field, with root valuations one and zero.
The local version of the radical theorem therefore applies.

For \(D\le5\), the primes in (0) are good except for the single case
\((p,n)=(7,3)\); the explicit discriminants are checked in the
accompanying verifier. Its reciprocal polynomial is
\[
                   f=Y^3+8Y^2+9Y+7,\qquad
                   \Delta=-4319=-7\cdot617.
\]
Modulo seven one has \(f=Y(Y-3)^2\). Hensel lifts the simple factor
\(Y\) to a linear factor over \(\mathbb Q_7\). The remaining quadratic
has discriminant of valuation one: its resultant with the linear
factor is a unit, and \(v_7(\Delta)=1\). Thus its splitting field is
a ramified quadratic extension, and the splitting field of \(f\)
has ramification index two at seven.
The isolated valuation vectors are \(2e_i\), so they prove root-class
independence modulo every odd prime. To handle squares directly,
put \(K=\mathbb Q(\alpha)\). Its stabilizer is \(S_2\), and all
quadratic subextensions of \(KFC/K\) are rational quadratic twists.
If a nonconstant root relation existed over the cyclotomic compositum,
subtracting a transposition conjugate in \(S_3\) would give a coordinate
difference, and then every coordinate difference by transitivity.
The resulting augmentation relations would make a rational twist of
\(\alpha\) square in \(K\). Its norm forces the twist to have
square class \(-7\).

But \(-7\alpha\) is not square in \(K\). Indeed \(f(1)=25\) and
\(f'(1)=28\), so Hensel gives an unramified degree-one prime above
five with \(\alpha\equiv1\); there \(-7\alpha\equiv3\), which is
nonsquare modulo five. Thus the only possible square relation is the
norm relation, exactly as in the general theorem. Its higher-power
argument now proves (4) here as well.

This completes the seed and all-power actions for every \(n\ge2\)
and every prime in (0).

## 10. Selecting an individual group without a seed-field computation

The program prime_leading_b2_group.py evaluates (1) exactly and then
selects every condition in (4). It does not construct the seed splitting
field. It also avoids factoring the potentially large integer
\(\Delta_{n,p}\).

To test whether \(\mathbb Q(\sqrt a)\) belongs to \(\mathbb Q(\zeta_M)\),
factor only \(M\). Remove from \(|a|\) all powers of primes dividing
\(2M\), recording their exponent parities. The remaining positive
integer must be a perfect square; otherwise a prime outside \(M\)
occurs in the quadratic conductor. When it is square, the recorded
parities and the sign of \(a\) give the squarefree core \(a_0\).
Its fundamental discriminant is \(a_0\) if \(a_0\equiv1\bmod4\),
and \(4a_0\) otherwise. Test whether its absolute value divides \(M\).
Applying this procedure to \(a=\Delta_{n,p}\) and
\(a=-p\Delta_{n,p}\) determines all the character conditions.

For example, the script gives group order \(48\) for \(p=3,n=3,u=2\),
order \(6\) for \(p=3,n=2,u=6\), and the mixed-conductor order
\(14784\) discussed in Section 1. Its conductor routine was checked
against complete squarefree extraction for all \(0<|a|\le200\) and
\(1\le M\le60\), comprising 24,000 exact comparisons.

## References and scope

1. *Polynomial Arithmetic Atlas*, “Prime-leading families and two complete
   strong Stern residual sequences,” source
   content/named-updates/2026-12-11-further-families/prime-leading-stern-residuals.html,
   commit 28b405798c46c0d9781b30aacadc05e4d4adab0f.
   The irreducibility input is reproduced in Section 2.
2. A. M. Odlyzko, *Bounds for discriminants and related estimates for class
   numbers, regulators and zeros of zeta functions: a survey of recent
   results*, Journal de Théorie des Nombres de Bordeaux **2** (1990),
   119–141, p.122, formulas (2.3)–(2.4),
   https://www.numdam.org/article/JTNB_1990__2_1_119_0.pdf.
3. L. Babai, *On the order of uniprimitive permutation groups*, Annals of
   Mathematics **113** (1981), 553–568, Theorem 6.14. See the exact
   formulation in A. Maróti, *Minimal degree, base size, order — selected
   topics on primitive permutation groups*, Theorem 3.1,
   https://www.renyi.hu/~maroti/SelectedTopics.pdf.
4. G. A. Jones, *Primitive permutation groups containing a cycle*,
   Bulletin of the Australian Mathematical Society **89** (2014),
   159–165, Theorem 1.1, https://doi.org/10.1017/S000497271300049X.
5. H. W. Lenstra, *Galois Groups of Radical Extensions*, Theorem 1.1,
   https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf.

The proof gives exact groups through explicit discriminant and conductor
tests. It does not settle the unrestricted prime-leading record, the
offset-thirteen Stern family, or a uniform assertion that every group
in (2) is symmetric.
