# Integral reciprocal-form octics: complete factorization and Galois groups

<span id="integral-octic-groups-theorem"></span>

## Theorem (all integer parameters)

Let
\[
 K_A(X)=(X^4+1)^2-AX^6,\qquad A\in\mathbb Z.
\]
Write \(D_4\) for the dihedral group of order eight, and \(V_4=C_2^2\).
The following table gives the Galois group of the entire polynomial over \(\mathbb Q\), including its reducible specializations.

| Parameter condition | Galois group |
|---|---|
| \(A=0\) | \(V_4\) |
| \(A=4\) | \(S_3\) |
| \(A=-4\) | \(S_3\times C_2\) |
| \(A=u^2\), \(u\ge1\), \(u\ne2\) | \(S_4\) |
| \(A=w^6-4w^2\), \(w\ge1\) | \(D_4\) |
| \(A=\pm s(s^2-4)\), \(s\ge1\), \(s\ne2\), outside the preceding rows | \(D_4\times C_2\) |
| Every remaining integer \(A\) | \(S_4\times C_2\) |

The displayed parameter sets are unambiguous. The positive-square and \(w^6-4w^2\) sets are disjoint. The signed cubic parametrization is tested simply by deciding whether \(|A|=3\) or \(|A|=s^3-4s\) for some integer \(s\ge3\); the latter function is strictly increasing.

The full irreducible factorization is as follows:

* \(K_0=(X^4+1)^2\), with \(X^4+1\) irreducible.
* \(K_4=(X-1)(X+1)(X^3-X^2-X-1)(X^3+X^2-X+1)\), and both cubics are irreducible.
* \(K_{-4}=(X^2+1)(X^6+3X^4-X^2+1)\), and both factors are irreducible.
* For \(A=u^2\), \(u\ge1\), \(u\ne2\), the two irreducible factors are \(X^4-uX^3+1\) and \(X^4+uX^3+1\).
* For \(A=w^6-4w^2\), the two irreducible factors are \(g_w(X)\) and \(g_w(-X)\), where
  \[
  g_w(X)=X^4+w^3X^3+2w^2X^2+2wX+1.
  \]
* In every other case \(K_A\) is irreducible.

No bounded computation or unresolved rational-point condition occurs in this statement.

## 1. Three small elliptic curves

We use the elementary two-isogeny descent for
\[
 E_{a,b}:y^2=x^3+ax^2+bx,\qquad b(a^2-4b)\ne0.
\]
Its dual is \(E'_{a,b}:y^2=x^3-2ax^2+(a^2-4b)x\). The homomorphism
\[
 \alpha_E:E(\mathbb Q)\longrightarrow\mathbb Q^\times/\mathbb Q^{\times2}
\]
sends \(O\) to \(1\), \((0,0)\) to \(b\), and \((x,y)\), \(x\ne0\), to \(x\). Its possible values are represented by squarefree signed divisors \(d\mid b\). Such a value occurs exactly when
\[
 N^2=dU^4+aU^2V^2+(b/d)V^4
 \tag{1.1}
\]
has the corresponding nonzero primitive solution (with the usual points at zero or infinity included). If \(r\) is the Mordell--Weil rank, then
\[
 2^r=\frac{|\alpha_E(E(\mathbb Q))|\,|\alpha_{E'}(E'(\mathbb Q))|}{4}.
 \tag{1.2}
\]
These are the standard two-isogeny formulas; all local tests below are supplied explicitly.

### Lemma 1

For each \(c\in\{3,27\}\),
\[
 E_c:\ y^2=x^3-cx
\]
has exactly the rational points \(O,(0,0)\).

**Proof.** On \(E_c\), the candidate squareclasses are \(1,-1,3,-3\). Classes \(1,-3\) occur at \(O,(0,0)\). For \(c=3\), the class \(-1\) would give \(N^2=-U^4+3V^4\), and class \(3\) would give \(N^2=3U^4-V^4\). Reduction modulo three first forces the variable with coefficient \(-1\) to be divisible by three, after which the right side has odd three-adic valuation, a contradiction to coprimality.

For \(c=27\), the two excluded equations are
\[
 N^2=-U^4+27V^4,\qquad N^2=3U^4-9V^4.
\]
For the first, reduction modulo three forces \(3\mid U\), and then the valuation is exactly three because \(3\nmid V\). For the second, \(3\nmid U\) gives valuation one; if \(3\mid U\), dividing by nine leaves a square congruent to \(-1\pmod3\). Thus again only \(1,-3\) occur.

The dual curves have equations \(y^2=x^3+4cx\). Since their real affine points have \(x\ge0\), only \(1,2,3,6\) can occur. The points \(O,(0,0)\) give \(1,3\). The covers for \(2,6\), modulo sixteen, are respectively
\[
 N^2\equiv2U^4+6V^4,\quad
 N^2\equiv6U^4+2V^4\pmod{16}
\]
for both values of \(c\). If \(U,V\) are not both even, the possible residues are \(2,6,8\), none square modulo sixteen. Hence both images have size two and (1.2) gives rank zero.

For \(c=3\), the numbers of points modulo five and seven are \(2,8\); for \(c=27\), they are \(10,8\). Both primes are of good reduction. Reduction at a good prime is injective on torsion prime to that characteristic. Applying the counts at both distinct primes bounds every primary torsion subgroup and shows that the full torsion order divides two in both cases. The two displayed points exhaust the rational points. \(\square\)

### Lemma 2

The curve \(E_4:y^2=x^3-4x\) has exactly \(O,(0,0),(2,0),(-2,0)\).

**Proof.** The descent image on \(E_4\) consists of the four classes \(1,-1,2,-2\), all represented by the displayed points. The dual curve is \(y^2=x^3+16x\), whose possible classes are \(1,2\) by positivity. The class two requires
\[
 N^2=2U^4+8V^4,
\]
whose nontrivial parity cases are \(2,8,10\pmod{16}\), impossible for a square. Thus the dual image has size one, and the rank is zero. The good-reduction counts at three and five are both four, bounding the torsion by four. \(\square\)

### Corollary 3 (three square obstructions)

1. For every nonzero rational \(A\), \(A(256-27A^2)\) is not a rational square.
2. For every nonzero rational \(s\), \(s(16-3s^2)\) and \(s(3s^2-16)\) are not rational squares.
3. For integers \(s\ge1\), \(s\ne2\), neither signed nonzero number \(\pm s(s^2-4)\) is a positive square.

**Proof.** A square \(z^2=A(256-27A^2)\) would produce a nonzero point on \(E_{27}\) by
\[
 (x,y)=(-27A/16,\,27z/64).
\]
For \(z^2=s(16-3s^2)\), take \((x,y)=(-3s/4,3z/8)\) on \(E_3\); for the negative sign use \((x,y)=(3s/4,3z/8)\). Finally \(z^2=s(s^2-4)\) is a point on \(E_4\); the positive opposite sign can only occur at \(s=1\), when it equals three, which is not square. \(\square\)

## 2. The quartic beneath the octic

Put
\[
 F_A(Y)=Y^4-AY^3+2Y^2+1.
\]
For \(A\ne0,\pm4\), this polynomial is irreducible. Indeed a rational root must be \(\pm1\), occurring only at \(A=\pm4\). A factorization into two monic integral quadratics with constant terms both \(1\) or both \(-1\) forces the cubic and linear coefficients to be equal or opposite; since the linear coefficient is zero this forces \(A=0\).

Its discriminant and cubic resolvent are
\[
 \operatorname{disc}F_A=A^2(256-27A^2),\qquad
 R_A(Z)=(Z-2)^2(Z+2)-A^2.
 \tag{2.1}
\]
For every nonzero integer \(A\), \(256-27A^2\) is nonsquare: it is negative for \(|A|\ge4\), and its values for \(|A|=1,2,3\) are \(229,148,13\).

An integer root \(r\) of \(R_A\) satisfies
\[
 A^2=(r-2)^2(r+2).
\]
Since \(A\ne0\), \(r\ne2\), so \(r+2=s^2\) for a positive integer \(s\), and
\[
 r=s^2-2,\qquad A=\pm s(s^2-4),\quad s\ne2.
\]
Conversely these formulas give an integer root. Therefore the resolvent is irreducible outside this explicit signed cubic locus, and the nonsquare discriminant gives Galois group \(S_4\).

On the cubic locus, the resolvent has exactly one rational root. Its remaining quadratic discriminant has squareclass \(16-3s^2\), which is \(13\) for \(s=1\) and is negative for \(s\ge3\). The Galois group is \(D_4\), as follows either from the quadratic-field calculation below, or from the standard quartic resolvent criterion.

Let \(y_1,y_2,y_3,y_4\) be the quartic roots, with
\[
 C=y_1y_2,\quad D=y_3y_4,\quad C+D=r,\quad CD=1.
\]
Then
\[
 \mathbb Q(C)=\mathbb Q(\sqrt{r^2-4})
 =\mathbb Q(\sqrt{s^2-4}).
\]
The discriminant quadratic field is \(\mathbb Q(\sqrt{16-3s^2})\), as is also immediate from
\[
256-27A^2=(16-3s^2)(3s^2-4)^2.
\] These fields are distinct: for \(s=1\) one is imaginary and one real, whereas for \(s\ge3\) their signs are reversed. Thus the group cannot be cyclic of order four and is \(D_4\).

Consequently the three quadratic subfields of the quartic splitting field are
\[
 \mathbb Q(\sqrt{d_1}),\qquad
 \mathbb Q(\sqrt{d_2}),\qquad
 \mathbb Q(\sqrt{d_1d_2}),
 \quad
 d_1=s^2-4,\quad d_2=16-3s^2.
 \tag{2.2}
\]
The unique quadratic subfield of a quartic root field is \(\mathbb Q(\sqrt{d_1})\). To see that this particular quadratic field lies in \(\mathbb Q(y_1)\), the stabilizer of \(y_1\) also fixes its unique partner \(y_2\) in the rational pairing, and hence fixes \(C=y_1y_2\). In the degree-four action of \(D_4\), a root stabilizer is a reflection subgroup of order two. Exactly one subgroup of order four contains it; this proves uniqueness.

## 3. A single common quadratic extension

If \(y\) is any root of \(F_A\), then
\[
 Ay=\left(\frac{y^2+1}{y}\right)^2.
 \tag{3.1}
\]
All roots are nonzero. Let \(L_A\) be the splitting field of \(F_A\), and \(M_A\) that of \(K_A\). Since the squares of the roots of \(K_A\) are exactly the roots of \(F_A\), \(L_A\subseteq M_A\). If \(x\) is any root of \(K_A\), then
\[
 \frac{x^4+1}{x^3}=\pm\sqrt A,
\]
so \(\sqrt A\in M_A\). Conversely all roots of \(K_A\) are
\[
 \pm\frac{y^2+1}{y\sqrt A},\qquad F_A(y)=0.
\]
Hence, for \(A\ne0\),
\[
 \boxed{M_A=L_A(\sqrt A).}
 \tag{3.2}
\]
Moreover a root \(x\), with \(y=x^2\), satisfies
\[
 \mathbb Q(x)=\mathbb Q(y,\sqrt A).
 \tag{3.3}
\]

### The \(S_4\) cases

The unique quadratic subfield of \(L_A\) is \(\mathbb Q(\sqrt{256-27A^2})\). By Corollary 3(1), \(\mathbb Q(\sqrt A)\) never equals this field. Thus \(\sqrt A\in L_A\) precisely when \(A\) is a rational square. For integer \(A\), this gives exactly the positive-square row. Otherwise the two Galois extensions are linearly disjoint and (3.2) gives \(S_4\times C_2\).

### The \(D_4\) cases

Write \(A=\varepsilon s(s^2-4)\), where \(\varepsilon\in\{1,-1\}\), \(s\ge1\), \(s\ne2\). Corollary 3(3) excludes rational-square \(A\). Its squareclass equals \(d_1\) exactly when \(\varepsilon s\) is a rational square, that is, exactly when \(\varepsilon=1\) and \(s=w^2\) is a positive integer square. Equality with \(d_2\) is excluded by Corollary 3(1), since \(d_2\) is the discriminant squareclass of \(F_A\). Equality with \(d_1d_2\) would say that \(\varepsilon s(16-3s^2)\) is a square, excluded by Corollary 3(2).

Thus \(\sqrt A\in L_A\) exactly when
\[
 A=w^2(w^4-4)=w^6-4w^2.
\]
In this case the group is \(D_4\); otherwise it is \(D_4\times C_2\).

## 4. Irreducibility and all exceptional factorizations

For \(A\ne0,\pm4\), the quartic \(F_A\) is irreducible. By (3.3), \(K_A\) is irreducible exactly when \(\sqrt A\notin\mathbb Q(y)\). A quartic root field with \(S_4\) closure contains no quadratic field, so the only reducible cases in this branch are positive-square \(A\). A quartic root field with \(D_4\) closure has the unique quadratic subfield \(\mathbb Q(\sqrt{d_1})\), so its reducible cases are exactly \(A=w^6-4w^2\). The displayed products for these two cases are verified by multiplication. Since every root has degree four, their quartic factors are irreducible.

For \(A=4\), the displayed linear/cubic factorization is immediate; the cubic \(X^3-X^2-X-1\) has discriminant \(-44\), and its reflected cubic has the same splitting field. Thus the whole group is \(S_3\).

For \(A=-4\), write \(F_{-4}(Y)=(Y+1)(Y^3+3Y^2-Y+1)\). The cubic is irreducible with discriminant \(-176\) and thus has an \(S_3\) splitting field whose unique quadratic subfield is \(\mathbb Q(\sqrt{-11})\). Equation (3.2) adjoins \(i\), an independent quadratic extension, giving \(S_3\times C_2\). Equation (3.3) shows that \(X^6+3X^4-X^2+1\) is irreducible: its root field is the compositum of a cubic field and \(\mathbb Q(i)\), of degree six.

Finally \(A=0\) yields \(\Phi_8(X)^2\), with splitting group \((\mathbb Z/8\mathbb Z)^\times\cong V_4\). This proves every entry of the theorem. \(\square\)

## 5. The exact permutation actions

For \(A\ne0\), choose \(b=\sqrt A\), label the four distinct roots of \(F_A\) by \(y_i\), and put
\[
x_i=\frac{y_i^2+1}{b y_i}.
\]
The octic roots are \((i,\epsilon)\leftrightarrow\epsilon x_i\), with \(\epsilon\in\{1,-1\}\). An automorphism acting as \(\sigma\) on the \(y_i\) and as \(b\mapsto\delta b\) acts by
\[
(i,\epsilon)\longmapsto(\sigma(i),\delta\epsilon).
\]

When \(\sqrt A\notin L_A\), the sign \(\delta\) is independent of \(\sigma\). This is the product action of \(S_4\times C_2\) or \(D_4\times C_2\) on the eight roots in the irreducible rows. At \(A=-4\), the \(S_3\) action on the four squared roots has one fixed point and one three-element orbit; the independent sign therefore gives orbits of lengths two and six, exactly the two displayed factors.

For positive-square \(A\), \(\delta=1\), so the two quartic factors are the two four-element orbits. At \(A=4\), the action fixes both rational roots and has the two cubic orbits. When \(A=w^6-4w^2\), the sign \(\delta\) is the quadratic character of \(\mathbb Q(\sqrt{d_1})\) inside \(L_A\): it is positive when \(\sigma\) preserves each block of the rational pairing, and negative when \(\sigma\) exchanges the two blocks. The two four-element orbits are precisely the roots of \(g_w(X)\) and \(g_w(-X)\). Each quartic has splitting field \(L_A\), because the squares of its four roots run through every root of the irreducible \(F_A\).

Finally, at \(A=0\) the four distinct roots are \(\zeta_8^j\), \(j\in\{1,3,5,7\}\), each of multiplicity two. The group \((\mathbb Z/8\mathbb Z)^\times\) acts by multiplication on these exponents.

## Sources and verification

The proof uses the classical quartic resolvent and two-isogeny descent, with the special-curve calculations and quadratic intersections established above.

- Keith Conrad, [*Galois groups of cubics and quartics (not in characteristic 2)*](https://kconrad.math.uconn.edu/blurbs/galoistheory/cubicquartic.pdf), especially Theorem 3.6 and §4.
- Andrej Dujella, [*Number Theory*, §15.5](https://web.math.pmf.unizg.hr/~duje/pdf/section15-5.pdf), equations (15.29)--(15.31), printed pp. 507--509, and Example 15.10, pp. 510--511.

The companion exact checker `scripts/family_groups/sparse/verify_quartic_octic.py` verifies all symbolic identities, all listed local obstructions and all good-reduction counts. Its bounded coefficient checks are diagnostics; the descent and field arguments above prove the theorem for every integer \(A\). This degree-eight classification does not assert a theorem for arbitrary further power substitutions.
