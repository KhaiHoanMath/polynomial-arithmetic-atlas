# Laguerre groups under normalized cyclic parameter covers

Every pair of rational branch points, every degree, and both positive powers.

Research proof prepared 13 December 2026. This extends translated parameter
powers to every cyclic parameter cover in the explicitly normalized family
below. All fields are function fields; no claim about every numerical
specialization or historical priority is made.

## 1. The family and the complete group table

Write

\[
 \mathcal L_n(Y;s)=(-1)^n n!L_n^{(s)}(Y)
 =\sum_{k=0}^n(-1)^{n+k}\frac{n!}{k!}
       \binom{n+s}{n-k}Y^k.
\tag{1}
\]

Fix distinct points \(\lambda,\mu\in\mathbb Q\cup\{\infty\}\), integers
\(n,d,b\ge1\), and an indeterminate \(t\). If one point is infinity,
label it \(\mu\). Define

\[
 s(t)=
 \begin{cases}
 \lambda+t^b,&\mu=\infty,\\
 \displaystyle\frac{\lambda-\mu t^b}{1-t^b},&\lambda,\mu\in\mathbb Q.
 \end{cases}
\tag{2}
\]

In the finite case, \((s-\lambda)/(s-\mu)=t^b\). Reversing the two
finite branch points is equivalent to replacing \(t\) by \(1/t\), so
the classification depends only on the unordered pair
\(\mathcal B=\{\lambda,\mu\}\).

The polynomial under study is \(\mathcal L_n(X^d;s(t))\) over
\(\mathbb Q(t)\) or \(\mathbb C(t)\). If a polynomial in two variables
is desired, in the finite case multiply it by \((1-t^b)^n\). This
does not change its roots or Galois group. The resulting polynomial is
primitive in \(X\), since its constant coefficient at \(t^b=1\) is
\((-1)^n(\lambda-\mu)^n\ne0\).

Let

\[
 W_{n,d}=(\mathbb Z/d\mathbb Z)^n\rtimes S_n,
 \qquad
 (v,\sigma):(i,j)\longmapsto(\sigma(i),j+v_i).
\tag{3}
\]

Write \(p(\sigma)\in\{0,1\}\) for permutation parity. For even \(d\),
define

\[
 \chi_{\mathrm{tw}}(v,\sigma)
       =(-1)^{\sum_i v_i}\operatorname{sgn}(\sigma).
\tag{4}
\]

**Theorem 1.** For every \(n\ge2\), the geometric Galois group is
\(W_{n,d}\) except for exactly the following rows. The column \(D\)
will also specify the arithmetic constant field.

| Degree | Branch pair \(\mathcal B\) | Extra condition | Exact geometric group | \(D\) |
|---|---|---|---|---|
| \(n=5\) | \(\{-2,-4\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | \(15\) |
| \(n=4\) | \(\{-2,-4\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | \(3\) |
| \(n=4\) or \(3\) | \(\{-1,-3\}\) | \(2\mid d\) and \(2\mid b\) | \(\ker\chi_{\mathrm{tw}}\) | \(3\) |
| \(n=3\) | \(\{-2,\infty\}\) | \(2\mid b\) | \(\ker(\operatorname{sgn})\) | \(3\) |
| \(n=2\) | \(\{-2,\infty\}\) | \(2\mid b\) | \((\mathbb Z/d\mathbb Z)^2\) | \(1\) |
| \(n=2\) | \(\{-1,\infty\}\) | \(2\mid d\) and \(2\mid b\) | \(\ker\chi_{\mathrm{tw}}\) | \(1\) |
| \(n=2\) | \(\{-1,-2\}\) | \(h=\gcd(d,b,4)>1\) | \(J_{d,h}\), defined below | \(1\) |

Here \(\operatorname{sgn}\) means the sign of the block permutation
\(\sigma\), and

\[
 J_{d,2}=
 \{(v_1,v_2,\sigma):v_1+v_2\equiv0\pmod2\},
\tag{5}
\]

\[
 J_{d,4}=
 \{(v_1,v_2,\sigma):v_1+v_2+2p(\sigma)\equiv0\pmod4\}.
\tag{6}
\]

The order of \(J_{d,h}\) is \(2d^2/h\). Every quadratic-kernel row
has order \(n!d^n/2\); all full-wreath rows have order \(n!d^n\).
In particular, **every \(n\ge6\) has the full wreath product for every
pair of distinct rational branch points and every positive \(d,b\)**.

Every polynomial in Theorem 1 is geometrically irreducible except the
row \(n=2,\mathcal B=\{-2,\infty\},2\mid b\). In that row, writing
\(b=2m\), its two exact irreducible factors are

\[
 \bigl(X^d-t^{2m}-t^m\bigr)
 \bigl(X^d-t^{2m}+t^m\bigr).
\tag{7}
\]

### Complete arithmetic action

In a full-wreath row the exact constant field is
\(\mathbb Q(\zeta_d)\), and the group consists of all

\[
 (i,j)\longmapsto(\sigma(i),u j+v_i),
 \qquad
 u\in(\mathbb Z/d\mathbb Z)^\times,
 \quad(v,\sigma)\in W_{n,d}.
\tag{8}
\]

In a quadratic-kernel row of the table, let \(\chi\) be the indicated
sign or twisted character and put

\[
 K=\mathbb Q(\zeta_d,\sqrt D).
\tag{9}
\]

The exact arithmetic group consists of all permutations (8) for which
there is \(\tau\in\operatorname{Gal}(K/\mathbb Q)\) such that

\[
 \tau(\zeta_d)=\zeta_d^u,
 \qquad
 \chi(v,\sigma)=\tau(\sqrt D)/\sqrt D.
\tag{10}
\]

This gives order \((n!d^n/2)[K:\mathbb Q]\), including the case
\(\sqrt D\in\mathbb Q(\zeta_d)\); no quadratic constant is counted
twice. The row with two fixed quadratic blocks uses the sign character,
so \(D=1\) forces \(\sigma=1\).

For the rows \(J_{d,h}\), the exact constants are
\(\mathbb Q(\zeta_d)\). All permutations (8) satisfying (5) or (6),
respectively, occur; the order is \(2d^2\varphi(d)/h\).

## 2. Classical identities and the full group before base change

Two identities following coefficient by coefficient from (1) are

\[
 \mathcal L_n(Y;-j)=Y^j\mathcal L_{n-j}(Y;j),
 \qquad
 \mathcal L_n(0;s)=(-1)^n\prod_{j=1}^n(s+j).
\tag{11}
\]

For \(1\le j\le n\), the polynomial
\(\mathcal L_{n-j}(Y;j)\) has distinct positive roots by Laguerre
orthogonality, and has nonzero constant coefficient. At \(s=-j\),
the first \(j\) roots therefore approach zero while the others remain
distinct nonzero roots. Writing \(z=s+j\), the constant coefficient
has valuation one, the coefficients below \(Y^j\) vanish modulo \(z\),
and the \(Y^j\) coefficient is a unit. After \(z=w^j,Y=wZ\), the
limiting equation is \(aZ^j+a_0=0\), with \(aa_0\ne0\).
Hensel lifting gives exactly one \(j\)-cycle on the spectral roots.
After \(Y=X^d\), positive local inertia is one \(jd\)-cycle and
its wreath coordinates satisfy

\[
 \sum_i v_i=1\pmod d,
 \qquad p(\sigma)=j-1\pmod2.
\tag{12}
\]

The spectral \(n\)-cycle proves transitivity. For \(n\ge3\), the
\((n-1)\)-cycle makes one point stabilizer transitive on the other
points, hence the group is doubly transitive. The transposition at
\(s=-2\) and its conjugates then give \(S_n\). The case \(n=2\)
is immediate.

At \(s=-1\), exactly one spectral root has a simple zero, and all
others are nonzero units. The spectral field is unramified there.
Taking its conjugate valuations shows that the spectral roots are
independent modulo \(d\)-th powers. Kummer duality therefore proves
that the full splitting group of \(\mathcal L_n(X^d;s)\) over
\(\mathbb C(s)\) is \(W_{n,d}\).

For clarity, the classical discriminant formula used to determine the
complete branch set is

\[
 \Delta_n(s)=\operatorname{disc}_Y\mathcal L_n(Y;s)
       =C_n\prod_{j=2}^n(s+j)^{j-1},
 \qquad C_n=\prod_{j=2}^n j^j.
\tag{13}
\]

This is Schur's formula; see Hajir (2005), equation (1.1). Here is a
short derivation, so its normalization is explicit. The monic recurrence
and derivative identity are

\[
 \mathcal L_n=(Y-2n-s+1)\mathcal L_{n-1}
       -(n-1)(n+s-1)\mathcal L_{n-2},
\tag{14}
\]

\[
 Y\mathcal L_n'=n\mathcal L_n+n(n+s)\mathcal L_{n-1}.
\tag{15}
\]

All polynomials in (14)--(15) have the same shape \(s\); these identities
also follow by comparing coefficients in (1). If
\(A_n=\operatorname{Res}(\mathcal L_n,\mathcal L_{n-1})\), (14) gives

\[
 A_n=(-1)^{n-1}[(n-1)(n+s-1)]^{n-1}A_{n-1},\quad A_1=1.
\]

Taking (15) over all roots of \(\mathcal L_n\), whose product is
\(N_n(s)=\prod_{j=1}^n(s+j)\), gives

\[
 N_n(s)\operatorname{Res}(\mathcal L_n,\mathcal L_n')
       =[n(n+s)]^nA_n.
\]

Inserting the recurrence for \(A_n\), and using
\(\Delta_n=(-1)^{n(n-1)/2}\operatorname{Res}(\mathcal L_n,\mathcal L_n')\),
proves (13). The identities are first read away from their finitely many
vanishing factors and then extended as polynomial identities.

Thus every finite branch point of the powered polynomial is among
\(-1,\ldots,-n\): outside them the spectral roots are nonzero and
distinct, and taking \(d\)-th roots is unramified. The abelianized
inertia at infinity is the inverse product of the finite inertias.

## 3. All cyclic intersections: no omitted orders or branch pairs

The abelianization of \(W_{n,d}\), for \(n\ge2\), is
\(C_d\times C_2\). Indeed, a character has the same value on every
coordinate rotation, because \(S_n\) conjugates those rotations, and its
restriction to \(S_n\) factors through sign. Thus every character is

\[
 \chi_{a,e}(v,\sigma)
     =q^{\sum_i v_i}\operatorname{sgn}(\sigma)^e,
 \qquad q=\zeta_d^a,\quad e\in\{0,1\}.
\tag{16}
\]

By (12), its local values are

\[
 q(-1)^{e(j-1)}\quad\text{at }s=-j,
 \qquad
 q^{-n}(-1)^{e n(n-1)/2}\quad\text{at infinity}.
\tag{17}
\]

Let \(L/\mathbb C(s)\) be the full powered splitting field and
\(E=\mathbb C(t)\), using (2). The extension \(E/\mathbb C(s)\)
is cyclic of degree \(b\), branched only at \(\mathcal B\), and every
nontrivial intermediate extension has exactly that branch pair.
Consequently \(I=L\cap E\) is cyclic and all its characters have
ramification support contained in \(\mathcal B\). Conversely, once a
cyclic subfield with those branch points is identified explicitly, its
intersection with (2) is determined by its degree and \(b\).

We now enumerate every character in (16) whose support can fit in two
points.

* If \(e=0,q\ne1\), every finite point \(-1,\ldots,-n\) lies in
  the support. Thus \(n\le2\). At \(n=2\), infinity is unramified
  exactly when \(q^2=1\), yielding the order-two rotation character at
  the pair \(\{-1,-2\}\).
* If \(e=1,q=1\), the support consists of the even-indexed finite
  points, together with infinity exactly when \(n(n-1)/2\) is odd.
  For \(n=5,4\) the support is \(\{-2,-4\}\); for \(n=3,2\)
  it is \(\{-2,\infty\}\). At \(n\ge6\) it contains at least
  three finite points.
* If \(e=1,q=-1\), which requires even \(d\), the support consists
  of the odd-indexed finite points, with infinity present exactly when
  \(n(n+1)/2\) is odd. It is \(\{-1,-3\}\) for \(n=4,3\),
  and \(\{-1,\infty\}\) for \(n=2\). At \(n\ge5\) there are
  at least three finite points.
* If \(e=1,q\notin\{1,-1\}\), every finite point is ramified, so
  again \(n\le2\). At \(n=2\), infinity is unramified exactly when
  \(q^2=-1\). This requires \(4\mid d\), gives \(q=\pm i\),
  and produces an order-four character supported at \(\{-1,-2\}\).

The trivial character is omitted from this list. At the pair
\(\{-1,-2\}\), the two order-four characters are inverses and their
square is the listed order-two rotation character. The allowable
characters therefore form a cyclic group of order \(\gcd(d,4)\).
At every other exceptional pair they form just the specified group of
order two. This proves that there is no additional cyclic quotient of
prime or composite order to consider.

### The cyclic subfields actually occur

For sign, the quadratic subfield is generated by \(\sqrt{\Delta_n(s)}\).
Formula (13) gives its rational square classes in the relevant degrees:

\[
 \begin{array}{c|c}
 n&\Delta_n(s)\text{ modulo rational squares}\\\hline
 2&s+2\\
 3&3(s+2)\\
 4&3(s+2)(s+4)\\
 5&15(s+2)(s+4).
 \end{array}
\tag{18}
\]

Let \(y_i\) be the spectral roots and choose \(\beta_i^d=y_i\).
For even \(d\), the product \((\prod_i\beta_i)^{d/2}\) transforms
by \((-1)^{\sum_i v_i}\) and has square \(N_n(s)\).
Multiplication by the spectral Vandermonde therefore gives the
\(\chi_{\mathrm{tw}}\)-field, with square class
\(N_n(s)\Delta_n(s)\). In the relevant degrees this is

\[
 \begin{array}{c|c}
 n&N_n(s)\Delta_n(s)\text{ modulo rational squares}\\\hline
 2&s+1\\
 3,4&3(s+1)(s+3).
 \end{array}
\tag{19}
\]

Over \(\mathbb C(s)\), every quadratic field in (18)--(19) is the
unique quadratic cover with its displayed branch pair. It lies in
\(E\) exactly when \(b\) is even.

For the final pair \(\{-1,-2\}\), label

\[
 r=\sqrt{s+2},\quad y_1=r^2+r,\quad y_2=r^2-r.
\]

If \(4\mid d\), set

\[
 z=\frac{(\beta_1\beta_2)^{d/4}}r.
 \quad\text{Then}\quad
 z^4=\frac{s+1}{s+2}.
\tag{20}
\]

It transforms by \(i^{v_1+v_2}\operatorname{sgn}(\sigma)\), precisely
the order-four character above. For even \(d\), its quadratic
analogue is

\[
 z_2=\frac{(\beta_1\beta_2)^{d/2}}{s+2},
 \qquad z_2^2=\frac{s+1}{s+2}.
\tag{21}
\]

When \(4\mid d\), \(z_2=z^2\). In the normalized cover with
\(\lambda=-1,\mu=-2\), the right-hand side of (20)--(21) is
\(t^b\). Its common subfield with \(E\) has degree
\(h=\gcd(d,b,4)\). The kernels of the corresponding characters are
exactly (5)--(6). Reversing the finite pair replaces this rational
function by its inverse and leaves the kernels unchanged.

For a Galois splitting field, the group after base change is
\(\operatorname{Gal}(L/I)\). This proves the entire geometric table.

Every group there is transitive except the sign kernel at \(n=2\).
For the sign kernel with \(n\ge3\), \(A_n\) is transitive on blocks
and all rotations occur. For a twisted kernel, the rotations
\(e_i-e_j\) move throughout each block, and every block permutation
has a compatible lift. For \(J_{d,h}\), \((1,-1)\) moves throughout
both blocks and a block swap has a compatible rotation vector. Thus
all these polynomials are irreducible. The factors in (7) each have a
radicand with a simple nonzero zero; their irreducibility follows by a
valuation and Kummer theory.

## 4. Exact arithmetic constants and compatible lifts

Every splitting field contains \(\mu_d\), from quotients of roots
within one block. In a full-wreath case, over \(\mathbb Q(\zeta_d)(t)\)
the arithmetic upper bound is \(W_{n,d}\), equal to the geometric
group. Thus no other constants occur and every action (8) is realized.

For a quadratic exception with two finite branch points \(-j,-k\),
the relevant square class in (18) or (19) is
\(D(s+j)(s+k)\). Under the cover (2),

\[
 (s+j)(s+k)=
 \frac{(k-j)^2t^b}{(1-t^b)^2}.
\tag{22}
\]

For even \(b\), this is a rational square. Consequently the normalized
sign or twisted eigenvector is a square root of \(D\), which belongs
to the constant field. For a branch pair \(\{-j,\infty\}\), the
corresponding assertion follows from \(s+j=t^b\). This proves
containment of \(K\) in (9) and the restriction (10).

Over \(K(t)\), that character condition gives the same upper bound as
the geometric group. Equality proves that \(K\) is the entire constant
field. Surjectivity on the constants and the full geometric kernel then
give every compatible action in (10).

For \(J_{d,2}\), normalize (21) to \(z_2=t^{b/2}\); for
\(J_{d,4}\), normalize (20) to \(z=t^{b/4}\). Such normalization is
possible by multiplying one \(\beta_i\) by a suitable \(\zeta_d\)-power.
The normalized element is rational, so arithmetic automorphisms must
fix it. Its transformation gives (5) or (6), independently of the
cyclotomic multiplier \(u\). Odd units preserve these congruences.
The arithmetic upper bound over \(\mathbb Q(\zeta_d)(t)\) is therefore
the geometric group itself. No extra constants occur, and all the
permitted semilinear actions are realized. This proves every arithmetic
assertion.

## 5. Degree one and an explicit quaternionic octic

At \(n=1\), the equation is \(X^d=s(t)+1\). If the branch pair is
not \(\{-1,\infty\}\), this radicand has a simple zero or a simple
pole. In the finite-pair case its poles at \(t^b=1\) are simple because
\(\lambda\ne\mu\); in the affine case it has simple nonzero zeros.
It therefore has order exactly \(d\) modulo \(d\)-th powers.
The geometric group is \(C_d\), the arithmetic group is
\(C_d\rtimes(\mathbb Z/d\mathbb Z)^\times\), and the exact constants
are \(\mathbb Q(\zeta_d)\).

At the pair \(\{-1,\infty\}\), put \(g=\gcd(d,b)\),
\(D_0=d/g\), \(B_0=b/g\). The equation is \(X^d=t^b\), with
geometric group \(C_{D_0}\), \(g\) geometric factors, and arithmetic
splitting field \(\mathbb Q(\zeta_d,t^{1/D_0})\). Its exact
irreducible factorization over \(\mathbb Q(t)\) is

\[
 X^d-t^b=\prod_{e\mid g}
       t^{B_0\varphi(e)}\Phi_e(X^{D_0}/t^{B_0}).
\tag{23}
\]

A root of a displayed factor recovers its primitive \(e\)-th root of
unity by taking \(X^{D_0}/t^{B_0}\). Over that cyclotomic constant field,
the valuation \(B_0\) is coprime to \(D_0\), so the remaining binomial
has degree \(D_0\). This proves that each displayed factor is
irreducible of degree \(D_0\varphi(e)\).

**Corollary 2 (quaternionic octics).** For every positive integer
\(m\), the polynomial

\[
 (1-t^{4m})^2X^8-2(1-t^{4m})X^4+t^{4m}
\tag{24}
\]

is irreducible over \(\mathbb C(t)\). Its geometric Galois group is
the quaternion group \(Q_8\), in its regular action on eight roots.
Its arithmetic group over \(\mathbb Q(t)\) has order 16, with exact
constant field \(\mathbb Q(i)\), and is given completely by

\[
 (k,j)\longmapsto(\sigma(k),u j+v_k),\qquad
 u\in\{1,3\}\pmod4,
 \quad v_1+v_2+2p(\sigma)\equiv0\pmod4.
\tag{25}
\]

Indeed, take \(n=2,d=4,b=4m\) and
\(s=(-1+2t^{4m})/(1-t^{4m})\). Formula (24) is the denominator-cleared
Laguerre polynomial. In the group \(J_{4,4}\), let
\(r=((1,-1),1)\) and \(q=((2,0),(12))\). They satisfy

\[
 r^4=1,\qquad r^2=q^2\ne1,\qquad qrq^{-1}=r^{-1}.
\]

They generate the order-eight group, proving \(J_{4,4}\cong Q_8\).
The arithmetic unit \(u=3\) doubles the order and gives (25).
No assertion about every rational numerical value of \(t\) is required
for, or inferred from, this function-field conclusion.

## 6. Attribution, comparison and verification

The Laguerre normalization, orthogonality, recurrence, and discriminant
are classical inputs. The argument above reproduces the local inertia
calculation and Schur discriminant derivation to make every normalization
and branch point explicit. The added conclusion is the complete cyclic
intersection classification and its arithmetic descent for all stated
branch pairs and all exponents.

The earlier Atlas note *Charlier and Laguerre affine powers* treats a
shape of the form \(\eta t^b\). The companion note in this investigation
first treats \(c+t^b\). The present theorem includes that translated
family and also the rational shapes in (2), retaining every low-degree
exception and identifying the quaternionic octics. It does not classify
every rational parameter map, which need not be cyclic, or every fixed
numerical Laguerre shape.

Sources:

1. NIST DLMF, [18.5.12](https://dlmf.nist.gov/18.5.E12) for the finite
   Laguerre sum; [18.3](https://dlmf.nist.gov/18.3) and
   [18.2(vi)](https://dlmf.nist.gov/18.2#vi) for orthogonality and simple
   positive zeros in the parameter range used in (11).
2. F. Hajir, *On the Galois group of generalized Laguerre polynomials*,
   J. Théor. Nombres Bordeaux 17 (2005), 517--525,
   [equation (1.1), printed page 518](https://ftp5.gwdg.de/pub/EMIS/journals/JTNB/2005-2/article6.pdf),
   [journal record](https://jtnb.centre-mersenne.org/item/JTNB_2005__17_2_517_0/).
   It attributes the monic discriminant formula to Schur. This note
   preserves that attribution and supplies the short resultant derivation
   above; it does not claim that Schur's original paper was inspected.
3. H. W. Lenstra Jr., *Galois Groups of Radical Extensions*,
   [Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
   for Kummer duality. The required relation subgroup is proved by the
   single-zero valuations at \(s=-1\).
4. [Earlier Atlas Charlier and Laguerre affine-power theorem](https://khaihoanmath.github.io/polynomial-arithmetic-atlas/named-polynomials/notes/charlier-laguerre-affine-actions.html),
   for comparison of the existing and added parameter scopes.

The finite checker independently verifies the recurrence and discriminant
identities, all character-support cases in stated finite ranges, the
rational square-class identities, and the quaternionic root action.
These checks are diagnostics; the exhaustive all-index classification
follows from (16)--(21).
