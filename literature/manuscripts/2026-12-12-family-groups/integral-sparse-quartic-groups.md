# Integral sparse quartics: complete factorization and Galois groups

<span id="integral-sparse-quartic-groups-theorem"></span>

## Complete theorem

Let
\[
 Q_{a,t}(X)=X^4-tX^3+aX^2+1,\qquad a,t\in\mathbb Z.
\]
Throughout \(D_4\) denotes the dihedral group of order eight. The Galois group is the group of the splitting field of the entire polynomial, including reducible and repeated-root cases.

### The even branch \(t=0\)

The polynomial is reducible exactly when
\[
 a=2-r^2\quad\text{or}\quad a=-2-r^2\qquad(r\in\mathbb Z_{\ge0}).
\]
Its group is trivial for \(a=-2\), is \(C_2\) in every other reducible case, and is \(V_4\) in every irreducible case. The factorizations are
\[
 X^4+(2-r^2)X^2+1=(X^2+rX+1)(X^2-rX+1),
\]
\[
 X^4+(-2-r^2)X^2+1=(X^2+rX-1)(X^2-rX-1).
\]
At \(a=-2\), the factorization is \((X-1)^2(X+1)^2\); at \(a=2\), it is \((X^2+1)^2\). All other displayed quadratic factors are irreducible.

### The reducible branch \(t\ne0\)

The polynomial is reducible exactly when \(t=\pm(a+2)\). It then has one linear factor and an irreducible cubic factor. Its group is
\[
 \boxed{C_3\quad\Longleftrightarrow\quad
 (a,|t|)=(-3,1)\text{ or }(-10,8),}
\]
and is \(S_3\) otherwise.

For \(t=a+2\), its factorization is
\[
 Q_{a,a+2}(X)=(X-1)\bigl(X^3-(a+1)X^2-X-1\bigr).
\]
For the opposite sign,
\[
 Q_{a,-a-2}(X)=(X+1)\bigl(X^3+(a+1)X^2-X+1\bigr).
\]
The transformation \(X\mapsto-X\) identifies their splitting fields.

### The irreducible branch \(t\ne0\)

Suppose \(t\ne\pm(a+2)\). Form the explicit integer
\[
 \Delta=16a^4-4a^3t^2-128a^2+144at^2-27t^4+256
 \tag{1}
\]
and the explicit cubic
\[
 R(Z)=Z^3-aZ^2-4Z+4a-t^2
      =(Z-a)(Z^2-4)-t^2.
 \tag{2}
\]
Then the complete group table is

| \(R\) has an integer root | \(\Delta\) is an integer square | Galois group |
|---|---|---|
| No | No | \(S_4\) |
| No | Yes | \(A_4\) |
| Yes | No | \(D_4\) |
| Yes | Yes | \(V_4\) |

In particular, **no polynomial in the entire integral family has cyclic quartic Galois group \(C_4\)**.

This is an exact terminating test for every integer pair. If \(c=4a-t^2\ne0\), it is enough to test the signed divisors \(r\mid c\) in (2). If \(c=0\), zero is an integer root. No rational-point search or unspecified number-field square test remains.

Examples include \(S_4\) at \((a,t)=(0,1)\), \(A_4\) at \((-7,3)\), \(D_4\) at \((1,2)\), and \(V_4\) at \((-122,480)\); the latter has resolvent roots \(-98,-62,38\).

### Root actions and multiplicities

In the irreducible branch, \(S_4,A_4,D_4,V_4\) have their natural transitive actions on four roots. For an irreducible even quartic, a root \(\alpha\) gives the root set \(\{\alpha,-\alpha,\alpha^{-1},-\alpha^{-1}\}\), and \(V_4\) acts regularly. In a reducible even case other than \(a=\pm2\), the nonidentity element of \(C_2\) exchanges the two roots of each of the two irreducible quadratic factors simultaneously. At \(a=2\), it exchanges the roots of the repeated factor \(X^2+1\); at \(a=-2\), both distinct roots are rational. In the reducible branch with \(t\ne0\), the group fixes the displayed rational root and acts as \(C_3\) or \(S_3\) on the three cubic roots.

## 1. Complete irreducibility and the even branch

By Gauss's lemma, any reducible monic integral quartic factors into a linear/cubic pair or two monic integral quadratics. A rational root must be \(1\) or \(-1\), and substitution gives \(t=a+2\) or \(t=-a-2\).

For a quadratic factorization write
\[
 Q_{a,t}=(X^2+bX+u)(X^2+cX+v),\qquad u,v\in\mathbb Z,\quad uv=1.
\]
Then \(u=v\in\{1,-1\}\). The cubic coefficient is \(b+c=-t\), while the linear coefficient is \(u(b+c)=0\). Hence \(t=0\), and \(c=-b\), giving \(a=2u-b^2\). This proves the full reducibility criterion.

For \(t=0\), the two factors in each displayed factorization have the same discriminant. The numbers \(r^2-4\) and \(r^2+4\) are nonsquares except for the explicitly listed \(a=-2\) boundary. Thus every other reducible case has a common quadratic splitting field. For an irreducible even member, all four roots lie in
\[
 \mathbb Q\bigl(\sqrt{-a+2},\sqrt{-a-2}\bigr),
\]
since they are the four signed combinations of the two square roots divided by two. Irreducibility forces this field to have degree four, giving \(V_4\).

For \(t=a+2\ne0\), the displayed cubic has neither \(1\) nor \(-1\) as a root (both values are \(-a-2\)), so it is irreducible. Its discriminant, on putting \(T=a+2\), is
\[
 -T(4T^2-13T+32).
 \tag{3}
\]
The quadratic factor \(4T^2-13T+32\) is positive for every real \(T\). Thus for \(T>0\) the group is \(S_3\). The exact treatment of \(T<0\) follows below.

## 2. The cyclic cubic exceptions

We use the standard two-isogeny descent for
\[
E_{a,b}:y^2=x^3+ax^2+bx,\qquad b(a^2-4b)\ne0,
\]
with dual curve \(E':y^2=x^3-2ax^2+(a^2-4b)x\). The squareclass map sends \(O\) to \(1\), \((0,0)\) to \(b\), and a point with nonzero abscissa to its abscissa modulo rational squares. Its image consists of classes represented by signed squarefree divisors \(d\mid b\); the relevant cover is
\[
N^2=dU^4+aU^2V^2+(b/d)V^4,\qquad \gcd(U,V)=1,
\]
with the zero and infinite points included. If the Mordell--Weil rank is \(r\), then
\[
2^r=\frac{|\alpha_E(E(\mathbb Q))|\,|\alpha_{E'}(E'(\mathbb Q))|}{4}.
\]
These are the two-isogeny formulas in Dujella, §15.5, equations (15.29)--(15.31).

### Lemma

The rational points on
\[
 E:y^2=x^3+13x^2+128x
\]
are exactly
\[
 O,\ (0,0),\ (4,28),\ (4,-28),\ (32,224),\ (32,-224).
 \tag{4}
\]

**Proof.** For the displayed curve the dual is
\[
 E':y^2=x^3-26x^2-343x.
\]
For \(E\), the quadratic \(x^2+13x+128\) is positive at every real \(x\), so every rational affine point has \(x\ge0\). Its possible squareclasses therefore reduce to \(1,2\), and both occur at \(O,(0,0)\). For \(E'\), the candidate squareclasses are \(1,-1,7,-7\), and \(1,-7\) occur at \(O,(0,0)\).

The class \(-1\) on \(E'\) would require a primitive solution of
\[
 N^2=-U^4-26U^2V^2+343V^4;
\]
the class \(7\) would require
\[
 N^2=7U^4-26U^2V^2-49V^4.
\]
For either equation, the parity cases \((U,V)\) odd/odd, odd/even, and even/odd yield respectively residue \(12\), a residue in \(\{7,15\}\), and a residue in \(\{7,15\}\), modulo sixteen. None is a square. Thus both descent images have size two, and the two-isogeny rank formula gives rank zero.

The good-reduction counts at three and five are both six. At a good prime \(p\), reduction is injective on torsion of order prime to \(p\). Using both primes bounds each primary torsion subgroup and hence the full rational torsion order by six, while the six points in (4) are distinct and lie on the curve. Hence they exhaust \(E(\mathbb Q)\). \(\square\)

Now write \(n=-T>0\). The square condition for (3) is
\[
 z^2=n(4n^2+13n+32).
\]
The transformation \((x,y)=(4n,4z)\) gives a point on \(E\). The lemma forces \(n=1\) or \(n=8\), and both values do yield squares. Thus \(a=T-2\) is \(-3\) or \(-10\), respectively. This proves precisely the two stated cyclic cubic exceptions.

The curve and its rank-zero property also appear in Halbeisen--Hungerbühler, *An elementary approach to Hessian curves with torsion group Z/6Z*, Section 9; the complete short descent above makes no appeal to a database or a bounded search.

## 3. Resolvent fields and exclusion of every cyclic quartic

The cubic (2) is the classical cubic resolvent. If the roots of \(Q_{a,t}\) are \(x_1,x_2,x_3,x_4\), its roots are the three pair-products
\[
 x_1x_2+x_3x_4,\quad
 x_1x_3+x_2x_4,\quad
 x_1x_4+x_2x_3.
\]
These are distinct because the quartic is separable. The discriminant of the resolvent equals the quartic discriminant (1).

The usual action of \(S_4\) on the three partitions into pairs gives the following possibilities. If \(R\) is irreducible, the quartic group is \(S_4\) or \(A_4\), distinguished by \(\Delta\). If \(R\) has a rational root and \(\Delta\) is a square, the quartic group is \(V_4\). If \(R\) has a rational root and \(\Delta\) is not a square, the possibilities are \(D_4\) and \(C_4\). We now exclude \(C_4\) arithmetically for every integral parameter.

Let \(r\in\mathbb Z\) be a resolvent root and put
\[
 h=r-a,\qquad N=h^2-4rh+16.
\]
Equation (2) gives
\[
 t^2=h(r^2-4),
 \tag{5}
\]
so \(h\ne0\) and \(r\ne\pm2\). The other two resolvent roots satisfy
\[
 Z^2+hZ+rh-4=0,
\]
whose discriminant is \(N\). Consequently the discriminant quadratic field is \(\mathbb Q(\sqrt N)\).

After relabeling, let \(C=x_1x_2\), \(D=x_3x_4\). Then \(C+D=r\) and \(CD=1\), whence
\[
 K_0=\mathbb Q(C)=\mathbb Q(\sqrt{r^2-4})
                  =\mathbb Q(\sqrt h).
 \tag{6}
\]
This field is nontrivial: for an integer \(r\ne\pm2\), \(r^2-4\) is never a rational square. If the quartic group were \(C_4\), (6) and the discriminant field would have to be its unique quadratic subfield. In particular, \(hN\) would be a rational square.

If \(h<0\), (5) implies \(r\in\{-1,0,1\}\), so \(K_0\) is imaginary. This is impossible in a cyclic quartic extension: its unique quadratic subfield is fixed by complex conjugation, hence is real.

Assume \(h>0\). For any odd prime \(p\mid h\), one has \(N\equiv16\pmod p\), so squarehood of \(hN\) forces \(v_p(h)\) even. Thus every odd prime occurs to even order in \(h\).

If \(v_2(h)\) is even, then \(h\) itself is an integer square, and (5) would make \(r^2-4\) a rational square, impossible. If \(v_2(h)=1\), then the three terms of \(N\) have two-adic valuations \(2\), at least \(3\), and \(4\), so \(v_2(N)=2\). If \(v_2(h)\ge3\) is odd, then those valuations are at least \(6\), at least \(5\), and \(4\), so \(v_2(N)=4\). In both cases \(v_2(hN)\) is odd, again impossible.

This excludes \(C_4\) in every case and proves the exact table. \(\square\)

## Sources and verification

The quartic-resolvent criterion and two-isogeny descent are classical. The proofs above supply the complete arithmetic exclusions and every exceptional parameter.

- Keith Conrad, [*Galois groups of cubics and quartics (not in characteristic 2)*](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf), Theorem 2.1, Theorem 3.6 and §4.
- Lorenz Halbeisen and Norbert Hungerbühler, [*An elementary approach to Hessian curves with torsion group Z/6Z*](https://people.math.ethz.ch/~halorenz/publications/pdf/Hesse.pdf), §9. This gives an independent antecedent for the curve \(y^2=x^3+13x^2+128x\); the full descent required here is included above.
- Andrej Dujella, [*Number Theory*, §15.5](https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf), equations (15.29)--(15.31), printed pp. 507--509.

The companion exact checker `scripts/family_groups/sparse/verify_quartic_octic.py` verifies the symbolic discriminants, resolvent identities, all local parity obstructions and the good-reduction counts used here. Its finite parameter checks are diagnostics; the proof above is valid for every integer pair.
