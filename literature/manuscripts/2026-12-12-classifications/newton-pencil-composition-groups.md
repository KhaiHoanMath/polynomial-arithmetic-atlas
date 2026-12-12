# Rational compositions of Newton pencils

<span id="newton-pencil-composition-groups-theorem"></span>

The roots of a composition come in blocks. First one chooses a root of the outer polynomial, then one takes its inverse images under the rational map. To determine the group one must show that the actions in distinct blocks can be chosen independently. The divisors in the proof below separate these actions even when several branch values lie on a Newton grid.

## The two pencils and the theorem {#pencils}

Let \(k\) have characteristic zero and let \(n\ge 1\). Fix lists \((a_i)\), \((b_i)\), \((c_i)\) in \(k\), indexed by \(0\le i<n\). Require distinct entries **within** each list. The first pencil needs only the first and third lists. Write
\[
\begin{aligned}
Q_j(A)&=\prod_{i=j}^{n-1}(A-a_i),\\
R_j(B)&=\prod_{i=j}^{n-1}(B-b_i),\\
P_j(Y)&=\prod_{i=0}^{j-1}(Y-c_i).
\end{aligned}
\]
All empty products are \(1\). Take \(\lambda_j\in k[A]\) satisfying
\[
\begin{gathered}
\deg\lambda_j\le j,\qquad \lambda_j(a_i)\ne0,\\
0\le i<n,\qquad 0\le j\le n.
\end{gathered}
\]
In particular \(\lambda_0\) is a nonzero constant. The two independent parameters are \(A,z\) in the first pencil and \(A,B\) in the second. Set
\[
\begin{aligned}
F^{\mathrm I}(Y)&=\sum_{j=0}^n\lambda_j(A)Q_j(A)P_j(Y)z^j,\\
F^{\mathrm {II}}(Y)&=\sum_{j=0}^n\lambda_j(A)Q_j(A)R_j(B)P_j(Y).
\end{aligned}
\]

Fix \(G=U/V\in k(X)\) of degree \(e\ge1\), with \(U,V\) coprime. Let \(M\) be the splitting field of \(U(X)-YV(X)\) over \(k(Y)\), let \(K=M\cap\overline k\), and put
\[
\begin{aligned}
H_{\mathrm{ar}}&=\operatorname{Gal}(M/k(Y)),\\
H&=\operatorname{Gal}(M/K(Y)),\\
\Gamma&=\operatorname{Gal}(K/k).
\end{aligned}
\]
The geometric monodromy group of \(G\) is \(H\), acting on \(e\) points. Denote restriction to \(K\) by \(h\mapsto\bar h\).

**Theorem.** For either pencil \(F\), the polynomial
\[
V(X)^n F(G(X))
\]
has degree \(ne\) and stays irreducible over the rational function field in the parameters with algebraically closed constants. Its geometric and arithmetic groups are respectively
\[
\begin{aligned}
\mathcal G_{\mathrm{geom}}&=H^n\rtimes S_n=H\wr S_n,\\
\mathcal G_{\mathrm{ar}}&=J_n\rtimes S_n,\\
J_n&=\{(h_i)\in H_{\mathrm{ar}}^n:\bar h_1=\cdots=\bar h_n\}.
\end{aligned}
\]
Its splitting field has exact constant field \(K\). The \(n\) blocks have size \(e\), the group \(S_n\) permutes the blocks and \(J_n\) acts coordinatewise. The single restriction on the arithmetic coordinates expresses their common action on the constants. This description works even when \(H_{\mathrm{ar}}\to\Gamma\) has no section.

For \(G=X\) both groups are \(S_n\). For \(G=X^d\) the geometric group is \(C_d\wr S_n\), and the arithmetic group is
\[
C_d^n\rtimes\bigl(S_n\times\operatorname{Gal}(k(\zeta_d)/k)\bigr).
\]
In the latter example the cyclotomic automorphism acts by the same scalar in all \(n\) blocks.

**Auxiliary parameters.** The nodes and coefficients may be defined over \(k(\mathbf s)\) for an additional independent tuple \(\mathbf s\). Throughout the applications \(G\) is defined over \(k\) and is independent of **all** parameters, including \(\mathbf s\). The map group is unchanged by the purely transcendental extension, with constants \(K(\mathbf s)\) relative to \(k(\mathbf s)\). The proof over \(\overline{k(\mathbf s)}\) gives a subgroup of the geometric group over \(\bar k(\mathbf s)\). The wreath product bound then gives equality. The arithmetic proof below therefore gives constants \(K\) relative to \(k\).

## Full symmetric group on the blocks {#base-monodromy}

Work over algebraically closed constants. The case \(n=1\) is immediate, so assume \(n\ge2\). Put \(A_*=a_{n-1}\), \(q_j=Q'_j(A_*)\ne0\) for \(j<n\). In the second pencil write \(B=1/z\) and multiply by \(z^n\). Both expressions now have the form
\[
\sum_{j=0}^n\lambda_j(A)Q_j(A)P_j(Y)z^j u_j(z),
\]
where \(u_j=1\) in the first pencil and \(u_j(z)=\prod_{i=j}^{n-1}(1-b_i z)\) in the second. Substitute \(A=A_*+tz^n\) and divide by \(\lambda_n(A_*)z^n\). This change of parameters is birational. The result \(\Phi(Y,t,z)\) is regular at \(z=0\), with
\[
\begin{aligned}
\Phi&=P_n(Y)+d_0t+zt(d_1Y+d_2)+O(z^2),\\
d_0&=\frac{\lambda_0q_0}{\lambda_n(A_*)},\qquad
d_1=\frac{\lambda_1(A_*)q_1}{\lambda_n(A_*)}.
\end{aligned}
\]
Indeed the \(j=0,1\) terms give both nonzero coefficients \(d_0,d_1\). The remaining lower terms start in order \(z^2\) or higher. The variation of \(\lambda_n\) contributes only in order \(z^n\) or higher.

For the analytic argument one may work over \(\mathbb C\). The finitely many coefficients lie in a finitely generated field over \(\mathbb Q\) that embeds in \(\mathbb C\). Geometric splitting-field degrees are invariant under algebraically closed extensions of constants, since a finite extension of a function field over algebraically closed constants is regular over those constants.

Let \(w\) be a zero of \(P'_n\) of multiplicity \(h\). Since the zeros of \(P_n\) are simple, \(v=P_n(w)\ne0\). Near \((w,-v/d_0,0)\) one can solve \(\Phi=0\) for \(t=T_z(Y)\) by the implicit function theorem. Then
\[
\begin{aligned}
-d_0T_z(Y)&=P_n(Y)(1-zL(Y))+O(z^2),\\
L(Y)&=(d_1Y+d_2)/d_0.
\end{aligned}
\]
Write \(P_n(w+u)=v+\gamma u^{h+1}+O(u^{h+2})\), with \(\gamma\ne0\). Setting \(u=z^{1/h}s\) in the critical point equation and dividing by \(z\) gives the initial equation
\[
(h+1)\gamma s^h=d_1v/d_0.
\]
Each of its \(h\) distinct nonzero roots lifts to a simple critical point for sufficiently small nonzero \(z\). For \(h>1\), the corresponding values of \(-d_0T_z\) are
\[
v-zvL(w)
-h\gamma s^{h+1}z^{1+1/h}+o(z^{1+1/h}),
\]
where \(s\) denotes the initial root. Since \(s^{h+1}\) is a common nonzero multiple of \(s\), these values are distinct. The analytic error of order \(z^2\) is harmless because \(1+1/h<2\). When \(h=1\) the cluster consists of a single critical point. Two different original points with the same critical value \(v\) acquire different linear shifts, by \(d_1v\ne0\).

Choose a disk in the \(t\)-plane containing all the finite branch points at \(z=0\) in its interior. The leading coefficient in \(Y\) tends uniformly to \(1\) on this disk. The discriminant in \(Y\) at \(z=0\) has degree \(n-1\) in \(t\). By uniform convergence and the argument principle its \(n-1\) zeros in the disk, counted with multiplicity, are precisely the simple zeros just found for small nonzero \(z\). Each supplies a transposition. On the boundary the permutation is unchanged up to conjugacy, hence is an \(n\)-cycle by total ramification of the polynomial map at infinity. A product of the transpositions is this boundary permutation. Their graph on the \(n\) sheets is therefore connected, and the edge transpositions generate \(S_n\).

These loops lie in the unbranched locus of the two-parameter family, so their permutations belong to its geometric group. Equivalently, analytic continuation of the local root germs along each loop preserves every rational relation over the functions of the two parameters. This proves the base assertion. In particular there are simple discriminant divisors meeting the region with \(A\) arbitrarily close to \(A_*\) and \(z\) arbitrarily small and nonzero.

## Evaluation away from the grid {#evaluation-divisors}

Fix a finite constant \(v\notin\{c_0,\dots,c_{n-1}\}\). We need a prime divisor on which a single root meets \(v\), the other roots avoid every fixed branch value, and the whole base polynomial remains separable.

### Irreducibility and distinction

In the first pencil \(F(v)\) is Eisenstein in \(z\) at \(A=A_*\). Its leading coefficient is nonzero there, every lower coefficient vanishes and the constant term \(\lambda_0 Q_0\) vanishes simply. A common factor of the coefficients would divide \(Q_0\), whereas the leading coefficient is nonzero at every \(a_i\).

In the second pencil reverse the polynomial in \(B\). Its constant term after reversal is \(\lambda_0Q_0\), and at \(A=A_*\) the unreversed polynomial is the nonzero constant \(\lambda_n(A_*)P_n(v)\). Again one has Eisenstein. The content is a unit, since at each \(A=a_i\) the first surviving term, \(j=i+1\), has uniquely highest degree in \(B\) and nonzero coefficient.

Thus either evaluation cuts out a prime divisor \(D_v\) of bidegree \((n,n)\). The first degree follows from \(\deg\lambda_j\le j\) and the coefficient \(\lambda_0Q_0\). The leading coefficient in \(Y\) is a unit at this prime, so no base root goes to infinity.

No evaluation \(F(w)\) at another finite constant \(w\) can be divisible by \(F(v)\). A grid evaluation in the first pencil has smaller \(z\)-degree. In the other cases divisibility forces proportionality by bidegree. Comparing the constant term in \(z\) or the \(B^n\)-coefficient gives proportionality factor \(1\). Comparing the \(z\)-coefficient or the \(B^{n-1}\)-coefficient then gives \(P_1(v)=P_1(w)\).

### Separability on the evaluation divisor

Assume \(n\ge2\). Solve \(\Phi(v,t,z)=0\) near \(z=0\), writing \(t=t_v(z)\) with \(t_v(0)=-P_n(v)/d_0\). The resulting arc lies on \(D_v\) away from \(z=0\). Subtraction of the evaluation at \(v\) gives
\[
\begin{aligned}
\Phi(Y,t_v(z),z)&=P_n(Y)-P_n(v)\\
&\quad+z\kappa_v(Y-v)+O(z^2),\\
\kappa_v&=-d_1P_n(v)/d_0\ne0.
\end{aligned}
\]
At a multiple limiting root \(w\ne v\) of multiplicity \(m\), the constant perturbation in the local variable \(Y-w\) has order one. Scaling \(Y-w=z^{1/m}s\) and dividing by \(z\) gives a binomial with distinct nonzero roots at \(z=0\). These roots lift. At \(w=v\) of multiplicity \(m>1\), first divide by the exact factor \(Y-v\). The same argument applies with \(m-1\) and constant perturbation \(z\kappa_v\). The remaining simple limiting roots lift directly.

Consequently the entire base polynomial is generically separable along \(D_v\), also immediate for \(n=1\). The base splitting extension is unramified there. Exactly one root \(Y_i\) reduces to \(v\), and \(Y_i-v\) has valuation one because \(F(v)\) vanishes simply and all other factors in its root product are units.

## Evaluation on the grid {#grid-divisors}

Along \(A=a_l\), exactly the terms with \(j\le l\) disappear. The fixed roots are
\[
c_0,c_1,\ldots,c_l.
\]
In the first pencil the coefficient of \(z^{l+1}\) in the specialization is a nonzero multiple of \(P_{l+1}(Y)\). In the second pencil this also holds for the coefficient of \(B^{n-l-1}\). This excludes all other fixed finite roots, while the leading coefficient in \(Y\) is a unit.

The whole fiber is generically separable. In the first pencil divide by \(z^n\) and let \(z\to\infty\). In the second specialize \(B=b_{n-1}\). Both tests give \(\lambda_n(a_l)P_n(Y)\), which has distinct roots. For any \(c_j\) with \(j\le l\), the derivative of \(F(c_j)\) with respect to \(A\) at \(a_l\) has nonzero constant term in \(z\), or nonzero leading coefficient in \(B\), equal to \(\lambda_0 Q'_0(a_l)\). Each of these fixed roots therefore moves to first order.

## From local inertia to the full group {#independent-inertia}

### The stabilizer of one block

Let \(\Omega=\bar k\). In the field \(\mathcal R\) obtained by adjoining one base root \(Y\) to the geometric parameter field, \(A,Y\) are algebraically independent. Indeed the remaining parameter is algebraic over \(\Omega(A,Y)\), by the defining equation with nonzero constant coefficient in \(z\) or leading coefficient in \(B\). The transcendence degree is two.

For every finite extension \(L/\Omega(Y)\), the same Eisenstein argument in the second parameter works over \(L[A]\), reversing in \(B\) when necessary. Thus
\[
\begin{aligned}
[\mathcal R L:L(A)]&=[\mathcal R:\Omega(Y,A)]=n,\\
[\mathcal R L:\mathcal R]&=[L:\Omega(Y)].
\end{aligned}
\]
Applying this to \(L=M\Omega\) gives the full group \(H\) on the chosen block over \(\mathcal R\). The stabilizer of that block in the full splitting group maps onto \(H\), since the block splitting extension over \(\mathcal R\) is Galois. The same Eisenstein proof over \(k\) works for the arithmetic map extension.

### The kernel on all blocks

The cleared composition has full degree. If \(G(\infty)=\infty\), its highest term comes from the leading \(Y\)-coefficient. Otherwise it comes from a nonzero multiple of \(F(G(\infty))\), which cannot vanish identically by its \(\lambda_0Q_0\) coefficient. No zero of \(V\) is a root of the composition. The blocks are thus genuine fibers of \(G\), each of size \(e\) since no generic base root is a fixed branch value.

The geometric group lies in \(H^n\rtimes S_n\) and maps onto \(S_n\), since applying \(G\) to the composed roots recovers all the base roots. At a divisor found above, pass to the strict henselization of the local valuation ring. If a root \(Y_i\) meets a branch value \(v\) to first order, a tame local equation of index \(m\) has the form \(u^m=Y_i-v\) after absorbing a unit. After the unramified base splitting step, the first-order parameter is still a uniformizer, so the local equation remains Eisenstein. Hence an inertia generator acts on this block as a generator of the branch inertia group. Every other block avoiding branch values is unramified. This argument uses local coordinates on the projective line, including the point at infinity in the source of \(G\).

For \(v\) off the grid this gives inertia in just one block. Conjugating by its stabilizer and permuting the blocks gives \(N^n\) in the block kernel, where \(N\lhd H\) is generated normally by all such branch groups. Process \(A=a_l\) in increasing order of \(l\). Modulo \(N^n\) there is at most one remaining nontrivial coordinate of this inertia, the one at \(c_l\). By conjugation, and then lifting modulo \(N^n\), the kernel contains the direct power of the group obtained by adding the normal closure of this inertia to \(N\).

At the end \(N=H\). Otherwise the quotient would give a nontrivial connected cover of the projective line branched at most at infinity. For degree \(d>1\) the [Riemann–Hurwitz formula](https://stacks.math.columbia.edu/tag/0C1B) would give
\[
\begin{aligned}
2g-2&=-2d+\sum_{P\mid\infty}(e_P-1)\\
&\le-d-1<-2.
\end{aligned}
\]
Thus the kernel is \(H^n\) and the geometric group is the full wreath product. The action is transitive. Indeed \(U(X)-YV(X)\) is irreducible over \(\Omega(Y)\) by coprimality and linearity in \(Y\), so \(H\) acts transitively on a generic fiber.

### Arithmetic action and constants

The field generated by the roots of each block contains a copy of the splitting field of \(U(X)-YV(X)\) over \(k(Y)\) with \(Y\) identified with the corresponding base root. Choose the identifications to act identically on \(K\), which can be done because \(H_{\mathrm{ar}}\to\Gamma\) is onto. Every arithmetic automorphism then gives the same restriction to \(K\) in all its coordinates. This bounds its group by \(J_n\rtimes S_n\), of order \(|H|^n n![K:k]\). The geometric order is already \(|H|^n n!\) and restriction to \(K\) is onto. Equality follows, including the assertion that there are no further constants.

## Separate rational changes of the two variables {#separate-rational-changes}

Let \(S\) denote \(z\) in the first pencil and \(B\) in the second. We first strengthen the geometric assertion to the one-variable field
\[
\overline{k(S)}(A).
\]
Its group is still \(H\wr S_n\). Moreover, let \(f,g\in k(X)\) be nonconstant rational functions, and use independent variables \(u,v\) to make the change
\[
A=f(u),\qquad S=g(v).
\]
The full theorem, including the arithmetic action and constants, survives provided \(f\) is unramified over each \(a_l\) for which \(c_l\) is a branch value of \(G\). In particular the original polynomial, with \(G=X\), has group \(S_n\) after **any** two such separate rational changes.

To see this, work over \(\Omega=\bar k\). The following inertia groups normally generate the geometric group.

* Take the nongrid evaluation divisors for the finite branch values of \(G\), and the divisors \(A=a_l\) for which \(c_l\) is a branch value. Their normal closure contains \(H^n\) by the [block argument](#independent-inertia). A grid divisor for which \(c_l\) is unbranched can be skipped, since every coordinate of its inertia already belongs to the preceding normal closure.
* For \(n\ge2\), take a divisor with a transposition in the base action. Restriction on inertia is surjective in a tower of Galois extensions. A lift of this transposition therefore belongs to the composed inertia, and its normal closure projects onto \(S_n\).

All these divisors dominate the \(S\)-line. The nongrid divisors also dominate the \(A\)-line, by their bidegrees. A transposition divisor dominating both lines occurs in the [deformation](#base-monodromy). There \(S=z\) or \(S=1/z\) varies, and along a branch of the discriminant
\[
A=A_*+tz^n,\qquad t\longrightarrow -P_n(w)/d_0\ne0.
\]
In particular \(A\) varies, too.

For any finite Galois extension \(E/\Omega(S)\), adjoining \(E\) is unramified at these divisors, since the valuations restrict trivially to \(\Omega(S)\). Their inertia groups must fix the intersection of \(E(A)\) with the composed splitting field. This intersection is trivial over the base by normal generation. Passing to the union of these extensions proves the assertion over \(\overline{k(S)}(A)\).

For the separate changes, take \(E\) to contain a root of \(g(v)=S\). Also adjoin the Galois closure of \(f(u)=A\) over \(\Omega(A)\). This extension, pulled back to the parameter plane, can ramify only above constant values of \(A\) in the branch locus of \(f\). These are excluded at the required grid divisors by hypothesis and at the other divisors by dominance. The compositum of the two extensions is therefore still unramified at all the indicated divisors. The same intersection argument gives the full geometric group. Restriction to \(K\) again gives the arithmetic group and exact constants.

The assertion applies with auxiliary parameter field \(k(\mathbf s)\) as well. For example, replacing the second coordinate by a quadratic rational function of a new independent variable requires no branch restriction. The following direct test is also useful for applications beyond the two pencils.

## Quadratic changes of the denominator parameter {#quadratic-descent}

Some families have a symmetric pair of lower parameters. We apply the second pencil with its second coordinate replaced by either
\[
S=B(D-B)\qquad\text{or}\qquad Z=B+D/B,
\]
where \(D\) is independent. The change back to the original \(B\) is quadratic, with discriminant \(D^2-4S\) or \(Z^2-4D\).

Suppose the base polynomial retains its degree and has distinct roots at the generic point of this discriminant divisor. If its roots also avoid the finite branch values of \(G\) and \(G(\infty)\) whenever finite, the cleared composition retains degree \(ne\) and has distinct roots there. Its splitting extension is unramified, whereas the quadratic extension ramifies. Their intersection is therefore trivial. Performing the check with algebraically closed constants preserves the geometric group, which also gives the full arithmetic conclusion by the same order argument.

For this test it suffices to exhibit a specialization on the divisor with simple roots avoiding those fixed values. Alternatively, each excluded value can be checked separately at the generic point. In particular, a nongrid evaluation has positive \(A\)-degree and is irreducible, so cannot be divisible by a prime in the second coordinate alone.

## Monomial changes of the family parameters {#torus-inertia}

The following consequence uses the locations of the inertia divisors above. Let \(\mathbf t=(t_1,\ldots,t_r)\) be the independent family parameters in their original coordinates. A dominant monomial substitution means
\[
\begin{gathered}
t_i=\eta_i\prod_{j=1}^s u_j^{m_{ij}},\qquad \eta_i\in k^\times,\\
m_{ij}\in\mathbb Z,\qquad \operatorname{rank}(m_{ij})=r,
\end{gathered}
\]
with \(u_1,\ldots,u_s\) independent. This includes simultaneous positive powers and allows extra parameters. It excludes identifications of independent parameters.

**Criterion.** Suppose the geometric composed group over \(\bar k(\mathbf t)\) is \(H\wr S_n\). It survives every such substitution if it is normally generated by inertia groups at divisors where every \(t_i\) is a unit.

Indeed, over \(\bar k\), Smith normal form reduces the substitution by invertible monomial changes to a finite abelian extension adjoining roots of monomials and a purely transcendental extension. The finite extension is unramified at every indicated divisor. Its intersection with the composed splitting field is Galois and unramified there, so every indicated inertia group is trivial on the intersection. Normal generation makes the intersection trivial. Extra independent variables do not change the group. The original constant field \(K\) is still present and the common upper bound \(J_n\rtimes S_n\) gives the exact arithmetic group and constants again.

**How to check the criterion.** The [normal generators above](#separate-rational-changes) suffice. They consist of the nongrid evaluation divisors, the relevant grid divisors and, when \(n\ge2\), one divisor supplying a transposition.

In applying this test, one can work over the algebraic closure of the auxiliary parameter field, treating \(A\) and the second pencil parameter as the two variables. If all original coordinates are units along the required divisors, adjoining arbitrary roots of these coordinates there is unramified. Indeed the finite extension from Smith normal form is contained, after extending constants, in the extension obtained by adjoining sufficiently divisible roots of all original coordinates. The geometric order attained after this larger extension is already a lower bound over \(\bar k\). This observation also permits a transcendental base \(q\) to occur among the coordinates of the monomial substitution when \(G\) is independent of \(q\).

Here are useful ways to locate the divisors.

* A nongrid prime has bidegree \((n,n)\). It cannot be a vertical or horizontal line. In the second pencil it cannot be an oblique line either, since its term \(\lambda_0 A^n B^n\) has total degree \(2n\) and cannot cancel.
* The grid divisors are \(A=a_l\), with the second coordinate free. A divisor producing a transposition can be chosen near \(A=a_{n-1}\) with \(z\) small and nonzero as in the [deformation](#base-monodromy). In the second pencil the second coordinate is then large. These descriptions allow the omitted zero and pole loci of the original parameters to be checked directly.
* In the quadratic changes above the required divisors can be chosen away from the branch divisor of the change. Nongrid primes have positive \(A\)-degree, grid divisors have the opposite direction to the branch divisor, and a transposition divisor can be taken with the second coordinate arbitrarily large. At an unramified base change the inertia groups are preserved up to conjugacy, as is seen over the strict henselization.

In particular, if the original coordinates are Laurent monomials in auxiliary variables, \(A\) and the second coordinate, and all \(a_l\ne0\), these tests apply at once. For the reciprocal quadratic change \(Z=B+D/B\) the original coordinate \(B\) is a unit above any finite \(Z\) when \(D\) is a unit, since both \(B\) and \(D/B\) are integral there. The same tests therefore apply to Laurent monomials involving \(B\).

### When the first grid divisor lies outside the torus {#first-grid-point}

Consider the first pencil
\[
F(Y)=\sum_{j=0}^n\binom nj
(A+j)_{n-j}Y^{\underline j}z^j,
\]
where the two factorials are rising and falling respectively. Here \(a_l=-l\) and \(c_l=l\), so the first divisor \(A=0\) may be unavailable. For \(n\ge2\) replace it by
\[
A=-nz,\quad F(1)=(A+1)_{n-1}(A+nz).
\]
Along this line \(F(v)=n!(v-1)z+O(z^2)\) for any fixed finite value \(v\). The first-order coefficient comes from the first two summands, hence \(1\) is the only fixed root. It moves to first order by the exact evaluation displayed above. At \(z=1\) one has \(F(Y)=(A+Y)_n\). Indeed, expand the left side of
\[
(1-t)^{-A}\left(1+\frac{t}{1-t}\right)^Y=(1-t)^{-A-Y}
\]
by the binomial theorem in \(t/(1-t)\), and compare \(n!\) times the coefficients of \(t^n\). At \(A=-n\) the roots \(1,\ldots,n\) are simple. The line is therefore generically separable. Only generic separability is needed, even if the test point lies outside a parameter chart.

This divisor isolates inertia at \(1\). The divisor \(A=-1\) then isolates inertia at \(0\) modulo the normal closure already obtained at \(1\). The remaining grid divisors \(A=-l\) for \(2\le l<n\) work in order. Together with all nongrid evaluations and a transposition divisor, this supplies the criterion whenever \(A,z\) are units there. For \(z=1-1/c\) the extra condition \(z\ne1\) holds generically on all these divisors as well.

In degree one the only base root is \(-A/z\). For \(z=1-1/c\), the line \(c=1\) is inside the torus and supplies the inertia at infinity by a simple pole. Every finite nonzero \(v\) has a separate divisor \(A=-v z\) inside the torus. The normal closure of these inertia groups is all of \(H\), by the same one-branch-point argument with \(0\) the only remaining point. For \(z=1/p\) the situation changes because \(-Ap\) is itself a monomial. The [Krawtchouk calculation](krawtchouk-rational-composition-groups.html#linear-pullback) treats that case.

## Finite products on a geometric grid {#q-coefficients}

Here are the scalar factors for the basic hypergeometric applications. Suppose \(q\ne0\) and \(q^h\ne1\) for \(1\le h\le n\). Put
\[
\begin{aligned}
(v;q)_j&=\prod_{i=0}^{j-1}(1-vq^i),\\
L_j&=\binom j2,\qquad r_j=\frac{(q^{-n};q)_j}{(q;q)_j},\\
D_j(A)&=(Aq^j;q)_{n-j}.
\end{aligned}
\]
All \(r_j\) are nonzero. On extracting the leading factors from the products one obtains
\[
\begin{aligned}
D_j(A)&=(-1)^{n-j}q^{L_n-L_j}Q_j(A),\\
(Y;q)_j&=(-1)^jq^{L_j}P_j(Y)
\end{aligned}
\]
with \(a_i=c_i=q^{-i}\). All nodes are distinct within each list. Consequently a summand \(r_j D_j(A)(Y;q)_j z^j\) gives the first pencil with
\[
\lambda_j=(-1)^n q^{L_n}r_j.
\]
In the second pencil suppose the term is
\[
r_j q^j(C;q)_jD_j(A)D_j(B)(Y;q)_j.
\]
The identical extraction for \(D_j(B)\) adds the nodes \(b_i=q^{-i}\) and yields
\[
\lambda_j=(-1)^j q^{2L_n-L_j+j}r_j(C;q)_j.
\]
One can take \(C=0\), in which case \((C;q)_j=1\). In applications with paired spectral factors the same calculation uses the actual leading coefficients of the linear factors in \(Y\).

All \(a_i\) here are nonzero. Thus, when the original parameters are recovered by Laurent monomials from the two pencil coordinates and independent auxiliary variables, the [monomial criterion](#torus-inertia) applies. At a fixed root of unity of order \(\ell\) the calculation covers every \(1\le n<\ell\). Higher degrees require a separate analysis of the periodic factors and their splitting fields.

## References and scope

A nonzero scalar depending only on parameters can be cleared before applying these arguments. It is a unit in the rational function field. Specializations in the proof are made on the displayed polynomial model, even at parameters where an original series denominator vanishes.

The [earlier denominator-reversal argument](denominator-reversal-hypergeometric-rational-compositions.html) establishes irreducibility of the rational compositions. The [earlier quadratic descent](quadratic-parameter-descent-hypergeometric-rational-compositions.html) gives the unramified intersection test. The present proof obtains the full root action and the exact constants.

* The Stacks Project, [Galois extensions and ramification](https://stacks.math.columbia.edu/tag/09E3), [tame ramification](https://stacks.math.columbia.edu/tag/0EXT) and [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B), for the local and curve-theoretic facts used above.
* J. Juul, [Iterates of Generic Polynomials and Generic Rational Functions](https://arxiv.org/abs/1410.3814), and J. König, D. Neftin and S. Rosenberg, [Polynomial compositions with large monodromy groups and applications to arithmetic dynamics](https://arxiv.org/abs/2401.17872), for related results about iterates and compositions. Here the outer pencil has prescribed coefficients and the inner rational map may be arbitrary.
* C. Fuchs, V. Mantova and U. Zannier, [On fewnomials, integral points and a toric version of Bertini's theorem](https://arxiv.org/abs/1412.4548), for related questions on pullback by isogenies. The monomial criterion here follows directly from ramification in the splitting field.
