# All radical powers of odd-degree prime-norm polynomials

Research continuation, 13 December 2026 (Asia/Shanghai).

This is a proved structural theorem conditional on an explicitly known seed
group. It does not determine an unknown seed group. Its application to the
Stern offset-eleven family is unconditional because the companion note
determines every seed group there.

## 1. Statement with both quadratic characters

Let \(f\in\mathbb Z[X]\) be monic and irreducible of odd degree \(D\).
Write its roots as \(\alpha_1,\ldots,\alpha_D\), put
\[
 \nu=\prod_i\alpha_i=(-1)^D f(0),
 \qquad \Delta=\operatorname{disc}(f),
\]
and assume that \(\nu\) is either \(p\) or \(-p\) for a rational prime
\(p\), including \(p=2\), and that \(p\nmid\Delta\).
Suppose that one of the following holds:

* \(D\ge5\), and the group \(G\) on the roots is \(A_D\) or \(S_D\);
* \(D=3\), and \(G=S_3\);
* \(D=1\), and \(G\) is the trivial group.

Let \(u\mid M\) be positive integers. The field in question is the
splitting field of \(f(X^u)\) together with all \(M\)-th roots of unity.
Let \(U_M=(\mathbb Z/M)^\times\).

If \(G=S_D\) is nontrivial, let
\[
 F=\mathbb Q(\sqrt\Delta),\qquad d=\operatorname{disc}(F).
\]
Otherwise set \(F=\mathbb Q\). Let
\[
 q=\operatorname{disc}\mathbb Q(\sqrt\nu).
\]
When \(F\ne\mathbb Q\), also put
\[
 q'=\operatorname{disc}\mathbb Q(\sqrt{\nu\Delta}).
\]
These are fundamental discriminants, so their absolute values are the
conductors of the associated quadratic characters.

Set \(c=2\) if \(F\ne\mathbb Q\) and \(|d|\mid M\), and \(c=1\)
otherwise. The group on the seed splitting field and the cyclotomic
field is
\[
 B=\{(\sigma,h)\in G\times U_M:
       \operatorname{sgn}\sigma=\chi_d(h)\text{ if }c=2\}.
 \tag{1}
\]

The norm \(\nu\) is square in that compositum precisely when
\[
 |q|\mid M
 \quad\hbox{or}\quad
 \bigl(F\ne\mathbb Q\ \hbox{and}\ |q'|\mid M\bigr).
 \tag{2}
\]
If (2) holds, define a character \(\rho:B\to\{\pm1\}\) as follows:
\[
 \rho(\sigma,h)=
 \begin{cases}
   \chi_q(h),&|q|\mid M,\\
   \operatorname{sgn}(\sigma)\chi_{q'}(h),&|q|\nmid M,\ |q'|\mid M.
 \end{cases}
 \tag{3}
\]
If both conductor conditions hold, the two expressions agree on \(B\).
Put \(\kappa=2\) when \(2\mid u\) and (2) holds, and \(\kappa=1\)
otherwise.

**Theorem.** Every \(f(X^u)\) is irreducible. Its full root action,
including the cyclotomic companion, is
\[
 \boxed{
 \mathcal G=
 \{(e,\sigma,h)\in(\mathbb Z/u)^D\rtimes B:
       (-1)^{\sum_i e_i}=\rho(\sigma,h)
                   \text{ if }\kappa=2\}.}
 \tag{4}
\]
Here \(B\) acts on the exponent module by permutation and multiplication
by \(h\). For \(\beta_i^u=\alpha_i\), the action on the roots is
\[
 \beta_i\zeta_u^j\longmapsto
 \beta_{\sigma(i)}\zeta_u^{\,hj+e_{\sigma(i)}};
 \tag{5}
\]
the action on \(\zeta_M\) is its usual \(h\)-th power action. All elements
in (4) occur. In particular,
\[
 |\mathcal G|=\frac{|G|\varphi(M)u^D}{c\kappa}.
 \tag{6}
\]
No uncomputed radical extension or relation lattice occurs on the
right-hand side.

## 2. Strong irreducibility needs only the prime norm

In fact this part needs neither the group hypothesis nor the good-prime
condition. For a root \(\alpha\) of \(f\), put \(K=\mathbb Q(\alpha)\).
If \(\beta^u=\alpha\) and \(t=[K(\beta):K]\le u\), then
\[
 \bigl(N_{K(\beta)/\mathbb Q}\beta\bigr)^u
       =\bigl(N_{K/\mathbb Q}\alpha\bigr)^t=\nu^t.
\]
Taking the \(p\)-adic valuation of this rational equality gives \(u\mid t\).
Thus \(t=u\), which proves \([\mathbb Q(\beta):\mathbb Q]=Du\).

## 3. Isolated valuations and the cyclotomic base

Let \(L\) be the splitting field of \(f\), \(C=\mathbb Q(\zeta_M)\),
and \(E=LC\). Since \(p\nmid\Delta\), \(L/\mathbb Q\) is unramified
at \(p\). The reduction of \(f\) has zero as a simple root: its constant
term has \(p\)-valuation one and the reduction is squarefree. At a chosen
prime of \(L\) over \(p\), exactly one root has valuation one and all the
other roots have valuation zero. By transitivity, there are valuations
\(v_i\) of \(L\) satisfying
\[
                    v_i(\alpha_j)=\delta_{ij}.
 \tag{7}
\]
Consequently the root classes are independent in
\(L^\times/L^{\times\ell}\) for every prime \(\ell\).

The maximal abelian subfield of \(L\) is \(F\). This is immediate from
the abelianizations of \(S_D,A_D,S_3\), and the trivial group in the
listed degrees. Hence \(L\cap C=F\cap C\), proving (1).
Moreover the commutator subgroup of \(\operatorname{Gal}(E/\mathbb Q)\)
is \(G'\) in the first coordinate and trivial in the second. Indeed it
is contained there, and surjects onto \(G'\). The maximal abelian
subfield of \(E\) is therefore \(FC\).

A quadratic field belongs to \(FC\) exactly when it belongs to \(C\),
or its product with \(F\) belongs to \(C\). The conductor criterion for
quadratic subfields of \(\mathbb Q(\zeta_M)\) proves (2), and applying
an automorphism to the indicated square roots proves (3).

## 4. Odd-prime relations, including the \(\zeta_3\) case

First suppose that \(\ell\) is odd and \(\zeta_\ell\notin L\).
If \(a\in L^\times\) is not an \(\ell\)-th power, then
\(X^\ell-a\) is irreducible. An elementary proof is useful here:
a proper factor of degree \(r\), \(1\le r<\ell\), would have constant
term \(b\in L\) with \((-b)^\ell=a^r\); Bezout's identity for
\((r,\ell)=1\) would make \(a\) an \(\ell\)-th power.

Such an \(a\) cannot become an \(\ell\)-th power in the abelian
extension \(E/L\). Otherwise \(L(a^{1/\ell})/L\), of degree \(\ell\),
would be normal, and would contain \(\zeta_\ell\). But the nontrivial
degree \([L(\zeta_\ell):L]\) divides \(\ell-1\), so cannot divide
\(\ell\). Applied to (7), this excludes every odd-prime relation over
\(E\) in this case.

The only possible exception to \(\zeta_\ell\notin L\) is
\(\ell=3\), \(G=S_D\), and \(F=\mathbb Q(\sqrt{-3})\).
It must be handled explicitly; the good-prime assumption alone would
not exclude it when \(p\ne3\).

In this case put \(T=L(\alpha_1^{1/3},\ldots,\alpha_D^{1/3})\).
By (7) and Kummer theory,
\(\operatorname{Gal}(T/L)=\mathbb F_3^D\).
Conjugation by \(g\in G\) acts as
\[
                       \operatorname{sgn}(g)P_g,
 \tag{8}
\]
where \(P_g\) permutes coordinates. On the other hand
\(\operatorname{Gal}(E/L)\) is central in
\(\operatorname{Gal}(E/\mathbb Q)\). Thus
\(\operatorname{Gal}((T\cap E)/L)\) is a quotient of
\(\mathbb F_3^D\) with trivial action (8).

For every coordinate \(i\), a transposition fixing \(i\) exists because
\(D\ge3\). It sends \(e_i\) to \(-e_i\), so the coinvariant relations
already kill \(e_i\). All coinvariants vanish. Hence \(T\cap E=L\),
and there are no cubic relations over \(E\) either.

Finally, if \(\ell^a\mid u\), reduction modulo \(\ell\), division of
all exponents by \(\ell\), and absorption of the resulting root of unity
using \(\mu_{\ell^a}\subset E\) prove by induction that there are no
nonzero relations modulo \(\ell^a\).

## 5. Quadratic relations and higher powers of two

Put \(T=L(\sqrt{\alpha_1},\ldots,\sqrt{\alpha_D})\). Equation (7) gives
\(\operatorname{Gal}(T/L)=\mathbb F_2^D\), with the natural
permutation action of \(G\). As above, the quotient for \(T\cap E\)
has trivial \(G\)-action. Transitivity makes the coinvariants of this
permutation module its one-dimensional sum quotient. It follows that
\[
                    T\cap E\subseteq L(\sqrt\nu).
\]
Equality holds exactly when (2) holds. Thus the square relation space
over \(E\) is zero, or precisely the span of \((1,\ldots,1)\).

For higher powers of two, suppose
\(\prod_i\alpha_i^{a_i}\in E^{\times2^k}\).
Subtract any permutation conjugate of its exponent vector. The
difference \(b\) has coordinate sum zero; modulo two it is a constant
relation. Since \(D\) is odd, that constant is zero. Divide by two and
absorb the possible root of unity, using \(\mu_{2^k}\subset E\).
Repeating gives \(b=0\bmod2^k\). Therefore every relation vector is
constant modulo \(2^k\), and all its possible relations come from \(\nu\).

The rational number \(\nu=\pm p\) is not a fourth power in \(E\).
Otherwise \(E\) would contain the splitting field of \(X^4-\nu\),
whose group is dihedral of order eight. To verify this group assertion,
Eisenstein gives irreducibility and the group embeds in \(D_4\).
Its discriminant has nonsquare class \(-\nu\), excluding \(V_4\).
A cyclic quartic splitting field would have a unique quadratic
subfield, but would contain both \(\mathbb Q(\sqrt\nu)\) and the
distinct field \(\mathbb Q(\sqrt{-\nu})\), a contradiction.

The commutator subgroup \(G'\) is \(A_D\) for \(D\ge5\), \(C_3\)
for the cubic case, or trivial for \(D=1\). None has a quotient \(C_2\).
A quotient onto \(D_4\), however, would map \(G'\) onto
\(D_4'=C_2\), which is impossible.

Thus when \(\nu\) is square in \(E\), its only nonzero relation
modulo \(2^k\) has exponent \(2^{k-1}\). If it is not square, it
has no relation. Combining the primary parts gives the exact relation
module
\[
 \{a\in(\mathbb Z/u)^D:\prod_i\alpha_i^{a_i}\in E^{\times u}\}
  =\begin{cases}
      \{0\},&\kappa=1,\\
      \{0,(u/2,\ldots,u/2)\},&\kappa=2.
    \end{cases}
 \tag{9}
\]

## 6. Passage from the relation module to the entire action

Kummer duality gives a kernel of order \(u^D/\kappa\) over \(E\).
When \(\kappa=2\), choose the roots \(\beta_i\) so that
\((\prod_i\beta_i)^{u/2}=\sqrt\nu\).
An automorphism with labels \((e,\sigma,h)\) then satisfies precisely
the character equation in (4). There are no further conditions:
the displayed subgroup has the field degree prescribed by (1) and (9).
The faithful embedding from the splitting group is therefore onto.

## 7. A local replacement for the good-prime hypothesis

The assumption \(p\nmid\Delta\) can be weakened in degree at least seven.
This extension is useful when collisions among unit roots cause
ramification in the seed splitting field.

**Theorem (two unramified primes).** Suppose \(D\ge7\) is odd,
\(G=A_D\) or \(S_D\), and the other hypotheses of Section 1 hold,
except possibly \(p\nmid\Delta\). Let \(K=\mathbb Q(\alpha)\).
Assume there are two primes \(\mathfrak p_0,\mathfrak p_1\) of \(K\)
above \(p\), both with ramification index one, such that
\[
 v_{\mathfrak p_0}(\alpha)=1,\qquad
 v_{\mathfrak p_1}(\alpha)=0.
 \tag{10}
\]
Then formulas (1)–(6) hold without change. In particular the hypothesis
is satisfied if the reduction of \(f\) has a simple zero root and at
least one other simple irreducible factor. In (2), the possibility
\(\nu\Delta\in\mathbb Q^{\times2}\) is allowed: then \(q'=1\)
and \(\chi_{q'}=1\).

**Proof.** The strong irreducibility and cyclotomic-base arguments of
Sections 2 and 3 are unchanged. It remains to establish the root
relations without the valuations (7).

Let \(H\) be the stabilizer of \(\alpha\) in \(G\), so \(H\) is
\(A_{D-1}\) or \(S_{D-1}\). The group
\(\operatorname{Gal}(E/K)\) embeds in \(H\times U_M\), and its
commutator is \(H'\) in the first coordinate. Since \(D-1\ge6\),
this commutator is the perfect group \(A_{D-1}\).
Consequently every solvable quotient of \(\operatorname{Gal}(E/K)\)
is abelian.

The maximal abelian subextension of \(E/K\) is \(KFC\).
Indeed \(L^{H'}=KF\), and the cyclotomic coordinate is abelian.
Furthermore \(K\cap FC=\mathbb Q\): this intersection is abelian over
\(\mathbb Q\), belongs to \(L\), hence lies in \(F\); its degree
also divides the odd number \(D\), whereas \([F:\mathbb Q]\le2\).
Thus every quadratic extension of \(K\) inside \(E\) is \(K(\sqrt a)\)
for a rational \(a\ne0\).

For every nonzero rational \(a\), equation (10) gives
\[
 v_{\mathfrak p_0}(a\alpha)-v_{\mathfrak p_1}(a\alpha)=1.
 \tag{11}
\]
Thus \(a\alpha\) cannot be an \(\ell\)-th power in \(K\) for any
prime \(\ell\). It cannot become square in \(E\) either: a quadratic
extension \(K(\sqrt{a\alpha})\subset E\) would equal \(K(\sqrt b)\)
for rational \(b\), making \((a/b)\alpha\) square in \(K\), contrary
to (11).

For odd \(\ell\), if an \(\ell\)-th root of \(a\alpha\) belonged
to \(E\), then its full splitting field over \(K\) would belong to \(E\).
The binomial is irreducible by (11), and its splitting group is a
solvable subgroup of
\(\mathbb F_\ell\rtimes\mathbb F_\ell^\times\).
It must therefore be abelian. That would make the degree-\(\ell\)
root field normal and force it to contain \(\zeta_\ell\).
But \(\zeta_\ell\notin K\), since \(K/\mathbb Q\) has odd degree,
and the nontrivial degree \([K(\zeta_\ell):K]\) divides \(\ell-1\),
so cannot divide \(\ell\). This contradiction proves
\[
 a\alpha\notin E^{\times\ell}
 \quad\text{for every rational }a\ne0\text{ and every prime }\ell.
 \tag{12}
\]
Likewise \(\nu\) is not an odd-prime power in \(E\). Its binomial
is Eisenstein at \(p\), and a splitting field in \(E\) would give a
nonabelian solvable quotient of \(\operatorname{Gal}(E/\mathbb Q)\),
whose commutator \(A_D\) is perfect.

Here is an elementary module observation, valid in every characteristic.
Any nonconstant vector in a \(G\)-stable subspace of
\(\mathbb F_\ell^D\) generates a subspace containing the augmentation
space \(\sum_i v_i=0\). Subtract a suitable three-cycle conjugate to
obtain a nonzero vector \(w\) supported on at most three positions.
Choose a nonzero coordinate \(i\) of \(w\) and two positions \(j,k\)
outside its support. Subtract its conjugate by \((i\,j\,k)\);
the result is \(w_i(e_i-e_j)\). The group \(A_D\) is transitive on
ordered pairs of distinct positions, so all coordinate differences
belong to the original subspace.

Apply this to the relation space of the roots modulo \(\ell\).
A nonconstant relation would therefore make every
\(\alpha_i/\alpha_j\) an \(\ell\)-th power in \(E\). If
\(\ell\nmid D\), Bezout's identity applied to
\(\alpha_i^D/\nu\in E^{\times\ell}\) would make
\(a\alpha_i\) an \(\ell\)-th power for a rational power \(a\)
of \(\nu\), contradicting (12). If \(\ell\mid D\), then
\(\ell\) is odd, and the product of the equal root classes would make
\(\nu\) an \(\ell\)-th power in \(E\), also impossible.

Thus every relation vector is constant. For odd \(\ell\) there are
none. For \(\ell=2\) there is exactly the norm relation when (2) holds.
The higher-power argument of Section 5, including the \(D_4\)
commutator obstruction to a fourth root of \(\nu\), is unchanged.
It yields (9), and Section 6 proves the full action. \(\square\)

The sufficient condition stated after (10) follows from Hensel
factorization. The simple factor \(X\) lifts to a root in \(\mathbb Q_p\)
with valuation one, since \(v_p(f(0))=1\). A different simple factor
lifts to an unramified local extension whose root is a unit. These
give the two completions in (10), even if other factors of the
reduction have multiplicity.

## 8. The local hypothesis cannot simply be dropped

Consider
\[
                 f(X)=X^3-2(X-1)^2.
\]
It is Eisenstein at two, has root norm two, and has discriminant
\(-76\), so its seed group is \(S_3\). For each root \(\alpha\),
\[
                z=\frac{\alpha^2}{\alpha-1}\in\mathbb Q(\alpha),
                \qquad z^2=2\alpha.
\]
Thus all three root square classes in the splitting field equal the
class of two. If \(L\) is the seed splitting field, the splitting field
of \(f(X^2)\) is \(L(\sqrt2)\), not a full independent square-root
extension. The unique quadratic subfield of \(L\) is
\(\mathbb Q(\sqrt{-19})\), so \(\sqrt2\notin L\), and the full group
is \(S_3\times C_2\), of order twelve. The polynomial \(f(X^2)\)
is nevertheless irreducible.

This example fails both local hypotheses: two divides the seed
discriminant, and the root field is totally ramified at two. It shows
why prime norm, odd degree, and a symmetric seed group alone do not
imply the radical formula of Section 1.

## 9. Source and scope

The field and character calculations above are proved here.
The Kummer duality used in Sections 4–6 is Theorem 1.1 of H. W. Lenstra,
*Galois Groups of Radical Extensions*,
https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf.
The conductor criterion is the standard classification of quadratic
subfields of cyclotomic fields by primitive quadratic Dirichlet characters.

The theorem includes positive and negative prime norms and the prime two.
It also explicitly treats the possible discriminant field
\(\mathbb Q(\sqrt{-3})\); omitting Section 4's twisted action would
leave a real gap for that case.
