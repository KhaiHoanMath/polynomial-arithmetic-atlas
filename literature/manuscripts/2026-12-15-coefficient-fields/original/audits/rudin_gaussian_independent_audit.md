# Independent audit: complete Gaussian Rudin–Shapiro factorization

15 December 2026, Asia/Shanghai. Source reviewed:
`research/round3/combinatorial/rudin_gaussian_classification.md`, Sections
1–4 as available at 17:32 UTC, together with the proposed all-input-power
and cyclotomic extensions. No repository files were changed.

## Verdict

The proof is sound and covers every index. For the rational residuals
`F_k=P_k/(X+1)^(k mod 2)` and `G_k=Q_k/(X-1)^(k mod 2)`, both remain
irreducible over `Q(i)` for every `k>=2` except `k=3`. At level three each
splits into two irreducible cubics. Every noncyclotomic Gaussian factor
thus obtained remains irreducible under every substitution `X -> X^r`.

The conclusions use the already proved rational irreducibility,
reciprocal-gcd theorem, and prime-phase substitution theorem. They do not
depend on a further unproved Gaussian autocorrelation-rigidity assertion.
This extends the coefficient field for the completed Rudin–Shapiro family;
it is not a completion of a different original Partial catalogue row.

## 1. Descent and integrality of a hypothetical Gaussian factor

Let `f` be monic and irreducible in `Z[X]`. If it becomes reducible over the
quadratic Galois field `Q(i)`, the Galois action on its irreducible factors
has one orbit of size two. Its factorization is therefore exactly
`f=h conjugate(h)`, with monic conjugate irreducibles of equal degree.
This rules out splitting when `deg f` is odd.

Every coefficient of the monic factor `h` is an algebraic integer, since
it is an elementary symmetric function of roots of `f`. A coefficient
also lies in `Q(i)`, hence belongs to `Z[i]`. Thus `h=U+iV`, with integer
polynomials `U,V`, and

\[
f=U^2+V^2.
\]

There is no missing rational scalar: both `f` and the two factors are
monic. At odd levels `P_k` and `F_k` are indeed monic. At even levels the
residual degree is odd, and multiplying by its leading sign makes it
monic without affecting irreducibility. This proves the even-level part
and legitimizes the integral sum-of-squares obstruction at odd levels.

## 2. Evaluation at minus one and the arithmetic obstruction

Independently from the recurrence at minus one, one obtains

\[
P_{2m}(-1)=2^m,\quad Q_{2m}(-1)=-2^m,\quad
P_{2m+1}(-1)=0,\quad Q_{2m+1}(-1)=2^{m+1}.
\]

For `k>=1`, put `A_k=P'_k(-1)`, `B_k=Q'_k(-1)`. Differentiating gives

\[
A_{k+1}=A_k+B_k-2^kQ_k(-1),\qquad
B_{k+1}=A_k-B_k+2^kQ_k(-1).
\]

Combining two levels, the odd subsequence
`C_m=F_(2m+1)(-1)=P'_(2m+1)(-1)` satisfies

\[
C_0=1,\qquad C_{m+1}=2C_m+2^{3m+3},\qquad
C_m=2^m\frac{4^{m+1}-1}{3}.
\]

This independently verifies the sign and exponent in the source formula.

For completeness, write `t=2^a u`, `u` odd. If `u>1`, choose a prime
`ell=3 mod 4` of odd valuation in `M=2^u-1`, which exists because
`M=3 mod 4`. Here `3` does not divide `M`. The exact factorization

\[
4^t-1=(2^u-1)\prod_{j=0}^{a}(2^{u2^j}+1)
\]

shows that every other displayed factor is `2 mod ell`. The odd valuation
therefore survives division by three and multiplication by `2^m`.
An integer sum of two squares cannot have such a valuation: modulo a
prime `3 mod 4`, vanishing of the sum forces both summands to vanish,
and repeated division removes the valuation in pairs. This is an
elementary valuation argument; no classification of primitive prime
divisors is required.

Consequently Gaussian splitting of an odd residual is possible only if
`m+1` is a power of two. The remaining nontrivial levels, after `k=3`,
are exactly `k=2^b-1`, `b>=3`.

## 3. Audit of the uniform modulo-seven argument

The source's paired-level vectors and matrices are correct. At level
`2j+1`, `5^(2^(2j+1))=4` modulo seven, and the following multiplier is
two. The derivatives of both monomials at five are `3*4^j`. Therefore

\[
v_{j+1}=Tv_j,\qquad w_{j+1}=Tw_j+3\cdot4^jUv_j,
\]

with

\[
T=\begin{pmatrix}3&3\\6&5\end{pmatrix},\quad
U=\begin{pmatrix}1&2\\6&0\end{pmatrix},\quad
J=\begin{pmatrix}0&1\\0&6\end{pmatrix}.
\]

I checked each matrix product directly:

\[
4JT-TJ=3U,\qquad
T^3=\begin{pmatrix}1&5\\3&2\end{pmatrix},\qquad T^4=5I.
\]

The initial difference is `w_0-Jv_0=(5,2)^t`; thus induction yields

\[
w_j=4^jJv_j+T^j(5,2)^t.
\]

Taking `j=4h+3` gives exactly

\[
P_{8h+7}(5)=0,\qquad
P'_{8h+7}(5)=5^h(1+3\cdot4^h).
\]

The second expression vanishes precisely for `h=2 mod 3`. For
`k=2^b-1`, `h=2^(b-3)-1` has residue zero or one modulo three. Therefore
every remaining level has a simple root at five. Since `5+1=6` is
nonzero modulo seven, division by the forced factor preserves simplicity.

If the residual were `U^2+V^2`, its vanishing at five would force
`U(5)=V(5)=0`, because minus one is a nonsquare in `F_7`. Its derivative
would then vanish too. This contradicts the verified simple root.

As a separate exact check, I iterated the autonomous six-coordinate state

\[
(P_k(5),Q_k(5),P'_k(5),Q'_k(5),5^{2^k},2^k)\pmod7.
\]

Its values at the relevant levels were:

| k | State |
|---|---|
| 1 | `(6,3,1,6,4,2)` |
| 7 | `(0,3,4,2,4,2)` |
| 15 | `(0,1,2,0,4,1)` |
| 31 | `(0,4,3,5,4,2)` |
| 49 | `(6,3,1,6,4,2)` |

Equality of the first and last states proves period 48 from level one
by the deterministic recurrence; `2^b-1` falls in classes 7, 15, or 31.
This is consistent with, and independent of, the source's stronger
symbolic matrix calculation.

## 4. Exceptional cubics and the companion sequence

Let

\[
A_\pm(X)=X^3-X^2+X\pm i,\qquad
B_\pm(X)=X^3\pm i(X^2+X+1).
\]

Then the exact residual factorizations are

\[
F_3=A_+A_-,\qquad G_3=-B_+B_-.
\]

The minus sign in the second identity is necessary: the leading
coefficient of `G_3` is minus one. All four cubics are irreducible over
`Q(i)`. Indeed, rational irreducibility of the sextic permits at most
two irreducible factors over a quadratic extension; the displayed
positive-degree conjugate pair must therefore already be complete.

For every level, with `d=deg F_k`, the companion relation is

\[
G_k(X)=(-1)^kX^dF_k(-1/X).
\]

The substitution, followed by reversal, preserves irreducibility for
polynomials with nonzero constant term. It therefore transfers the
all-level Gaussian classification from `F_k` to `G_k`.

## 5. Why all input powers follow

Each Gaussian irreducible factor just listed divides the corresponding
real residual. If such a factor `A` were Hermitian-reciprocal, its
Hermitian reversal would be associated to `A`. But conjugation preserves
the real residual, so this would force `A` to divide both that residual
and its ordinary reversal. The established ordinary reciprocal gcd is
one for the residuals, even after extending scalars. This is impossible.

Every Gaussian residual factor is therefore non-Hermitian-reciprocal.
The existing prime-phase theorem applies with `p=2`, coefficients in
the fourth roots of unity, base field `Q(i)`, and length `2^k`. It proves
that each such factor `A(X^r)` is irreducible over `Q(i)` for every
integer `r>=1`. In particular:

* for `k>=2`, `k!=3`, both `F_k(X^r)` and `G_k(X^r)` are irreducible;
* at `k=3`, the complete noncyclotomic factors are `A_+(X^r), A_-(X^r)`
  and, respectively, `B_+(X^r), B_-(X^r)`.

Distinct base factors remain coprime after substitution: a common root
would map to a common root of the base factors. All factors are separable,
because their roots are nonzero and the characteristic is zero.

## 6. Complete cyclotomic factors over Q(i)

For every `d>=1`, the cyclotomic polynomial `Phi_d` remains irreducible
over `Q(i)` exactly when four does not divide `d`. Indeed

\[
[\mathbb Q(i,\zeta_d):\mathbb Q(i)]
=\frac{\varphi(\operatorname{lcm}(4,d))}{2}
=\begin{cases}\varphi(d),&4\nmid d,\\
\varphi(d)/2,&4\mid d.
\end{cases}
\]

When `4|d`, choose `zeta_d=exp(2*pi*i/d)`. The two monic irreducible
factors are

\[
\Phi_d^\pm(X)=
\prod_{\substack{1\le a\le d,\ (a,d)=1\\a\equiv\pm1\pmod4}}
(X-\zeta_d^a).
\]

Their coefficients lie in `Z[i]`, they have degree `phi(d)/2`, and they
are conjugate. This follows from the subgroup of cyclotomic automorphisms
fixing `i=zeta_d^(d/4)`, namely the exponents congruent to one modulo four.
It also handles `d=4`, where the factors are linear.

Thus the forced factors at odd levels are completely factored by

\[
X^r-1=\prod_{d\mid r}\Phi_d(X),\qquad
X^r+1=\prod_{\substack{d\mid2r\\d\nmid r}}\Phi_d(X),
\]

and splitting each `Phi_d` with `4|d` into its displayed Gaussian pair.
They cannot overlap a residual factor, by the established absence of
unit-circle roots in the residuals.

The small levels must retain their explicit unit cases: at `k=0`,
both polynomials are one; at `k=1`, the two polynomials are `X^r+1`
and `1-X^r`, respectively. At even levels `k>=2` there is no forced
cyclotomic factor. At odd levels `k>=3` the displayed cyclotomic part
is followed by the single residual, except for the two exceptional
cubic compositions when `k=3`. This exhausts all indices and all positive
input powers without an unstated small-case exception.

## 7. Audit of the subsequently added autocorrelation-mate count

The source's later Sections 5–6 are also sound. For a Gaussian integral
mate `H H^dagger=P_k P_k^*`, the endpoint identity forces `H(0)` and the
leading coefficient to be Gaussian units. Multiplication by a Gaussian
unit therefore permits the normalization `H(0)=1` without altering the
identity.

At a nonexceptional level there is one non-Hermitian irreducible factor
pair, and at level three there are two distinct pairs. Ordinary reciprocal
coprimality of the rational residual ensures that no member of one pair
coincides with a member of the other. The self-Hermitian factor `X+1`,
when present, must have multiplicity one in a mate, since its target
multiplicity is two. Unique factorization over `Q(i)` gives respectively
two and four choices; the constant normalization fixes the unit. Each
choice is integral because all factors have Gaussian-integral coefficients
and unit constant coefficients. The counts are one at `k=0,1`, two at
`k>=2`, `k!=3`, and four at `k=3`.

For a nonexceptional level the normalized pair is precisely `P_k` and
`(-1)^(k-1)P_k^*`. At level three the additional pair is

\[
R=1+iX-iX^2+X^3+X^4-iX^5+iX^6+X^7,
\qquad\overline R.
\]

I independently multiplied the factors and obtained
`conjugate(R)=-i(X+1)A_+ A_-^dagger`, with `A_+` and `A_-` as in
Section 4. This verifies the unit and the conjugation in the source's
explicit identity. The existing phase theorem supplies the coefficients
in the fourth roots of unity and the bijection of mates after every
input power. Consequently the normalized counts and displayed lists
remain complete after `X -> X^r` for every positive `r`.
