# Dyadic necklaces at all integral levels

<span id="dyadic-necklace-integer-groups-theorem"></span>

At index \(2^r\), substituting \(X^u\) in the integral necklace numerator gives \(d=2^{r-1}u\). Already \(r=1\) allows all positive \(d\).

The family is
\[
P_{c,d}(X)=X^{2d}-X^d-c,\qquad c\in\mathbb Z,\quad d\ge1.
\]
The [trace-one criterion](dyadic-necklace-integral-levels.html#ffi-thm-trace-one-composition) decides irreducibility. The following theorem determines the exact arithmetic permutation group, even when the polynomial is reducible. For positive levels with \(1+4c\) nonsquare there is also a [closed character formula](dyadic-necklace-positive-groups.html). For \(c=t(t+1)>0\) with \(t\) a positive integer,
\[
 P_{c,d}(X)=(X^d-t-1)(X^d+t).
\]
The algorithm accounts for the intersection of the two splitting fields.

## 1. Complete classification

The cases \(c=0,-1\) have the direct descriptions in Section 8. Suppose
\(c\ne0,-1\). Write uniquely
\[
1+4c=sv^2
\]
with \(s\) a signed squarefree integer and \(v>0\), and put
\[
K=\mathbb Q(\sqrt s),\quad
\alpha=\frac{1+v\sqrt s}{2},\quad
\beta=\frac{1-v\sqrt s}{2},\quad
F=K(\zeta_d).
\]
When \(s=1\), interpret \(K=\mathbb Q\). Let
\[
w_K=\begin{cases}6&s=-3,\\2&s\ne-3,\end{cases}
\qquad w=\gcd(d,w_K),\qquad m=d/w.
\]
Since \(s\equiv1\pmod4\), the field \(\mathbb Q(i)\) cannot occur. Consequently
\(w_K=\#\mu(K)\) and
\[
\boxed{w\in\{1,2,3,6\}.}
\]

For every \((e,f)\in\{0,\ldots,d-1\}^2\), perform these three steps:

1. Set \(a=\alpha^e\beta^f\). By the finite quadratic search of Section 4,
   decide whether \(b^d=a^w\) for some \(b\in K\). If no \(b\) exists, discard
   this pair.
2. For any such \(b\), find the unique \(j\in\{0,\ldots,w-1\}\) with
   \(a/b^m=\zeta_w^j\), where \(\zeta_w=\zeta_d^m\).
3. Test whether
   \[
   T^w-b\zeta_d^j                                            \tag{1}
   \]
   has a root in \(F\). Include \((e,f)\) in \(R\) precisely when this succeeds,
   retaining one root \(\delta_{e,f}\).

All steps terminate. Section 5 supplies a finite exact alternative to
number-field factorization for the last test. The output is exactly
\[
R=\{(e,f)\in(\mathbb Z/d)^2:
        \alpha^e\beta^f\in F^{*d}\}.                          \tag{2}
\]
In particular \(R\) is a subgroup, which is also a useful check.

By the finite search of Section 6, choose
\(\kappa_{e,f}\in\delta_{e,f}\mu_d\subset F\) with \(\kappa_{0,0}=1\) and
\[
\kappa_{e,f}\kappa_{e',f'}
 =\kappa_{e+e'\bmod d,f+f'\bmod d}
  \alpha^{\lfloor(e+e')/d\rfloor}
  \beta^{\lfloor(f+f')/d\rfloor}.                            \tag{3}
\]

The base group \(B=\operatorname{Gal}(F/\mathbb Q)\) has known elements
\(\sigma_{\epsilon,u}\), acting by
\[
\zeta_d\longmapsto\zeta_d^u,\qquad
\sqrt s\longmapsto(-1)^\epsilon\sqrt s.
\]
Explicitly,
\[
B=\begin{cases}
\{(0,u):u\in(\mathbb Z/d)^\times\},&s=1,\\
\{0,1\}\times(\mathbb Z/d)^\times,&s\ne1,\ |s|\nmid d,\\
\{(\epsilon,u):(-1)^\epsilon=\chi_s(u)\},
     &s\ne1,\ |s|\mid d,
\end{cases}                                                  \tag{4}
\]
where \(\chi_s\) is the quadratic character of fundamental discriminant \(s\).
For \(d=1\), use the one-element unit group. Formula (4) is the usual
quadratic-subfield description of a cyclotomic field. It can alternatively be
implemented by checking the proposed images exactly in the specified field.

Write \(S_0(e,f)=(e,f)\), \(S_1(e,f)=(f,e)\). For \(\sigma=\sigma_{\epsilon,u}\)
and \(r\in R\), define \(q_\sigma(r)\in\mathbb Z/d\) by
\[
\zeta_d^{q_\sigma(r)}
  =\frac{\sigma(\kappa_r)}{\kappa_{S_\epsilon(r)}}.             \tag{5}
\]
The quotient is a \(d\)-th root of unity, so \(q_\sigma(r)\) is found by
comparison with the finite list \(1,\zeta_d,\ldots,\zeta_d^{d-1}\).

**Theorem.** The exact splitting-field permutation group of \(P_{c,d}\) is
\[
\boxed{\begin{gathered}
G_{c,d}=\{g_{t_1,t_2,\epsilon,u}:
  (\epsilon,u)\in B,\ t_1,t_2\in\mathbb Z/d,\\
e t_1+f t_2\equiv q_{\epsilon,u}(e,f)\pmod d
          \quad\text{for every }(e,f)\in R\},\\
g_{t_1,t_2,\epsilon,u}(i,j)
  =(i\mathbin{\oplus}\epsilon,\ uj+t_{i+1}),
 \qquad i\in\{0,1\},\quad j\in\mathbb Z/d .
\end{gathered}}                                               \tag{6}
\]
Here roots \((0,j)\), \((1,j)\) mean \(\zeta_d^jU,\zeta_d^jV\) for appropriate
\(U^d=\alpha,V^d=\beta\). Different choices satisfying (3) merely relabel the
roots and conjugate the subgroup of \(S_{2d}\).

If \(E\) is the splitting field, then
\[
\boxed{\operatorname{Gal}(E/F)=R^\perp,\qquad
 |G_{c,d}|=|B|\,d^2/|R|.}                                    \tag{7}
\]
The group action determines all irreducible factor degrees as orbit sizes.
Orbit products are the corresponding irreducible factors. The theorem thus
covers reducible as well as irreducible members and specifies the extension,
not merely its order or an unspecified semidirect-product shape.

## 2. Schinzel's abelian-binomial theorem, with proof

**Lemma.** Let \(k\) be a characteristic-zero field, \(a\in k^*\), and \(n\ge1\).
Put \(w=\#\mu_n(k)\). The splitting field \(L=k(\mu_n,\gamma)\), \(\gamma^n=a\),
is abelian over \(k\) if and only if
\[
a^w=b^n\quad\text{for some }b\in k^*.                         \tag{8}
\]

**Proof.** Suppose \(L/k\) is abelian. For \(\sigma\in\operatorname{Gal}(L/k)\),
choose \(k_\sigma\in\mathbb Z\) so that \(\sigma(\zeta)=\zeta^{k_\sigma}\) on
\(\mu_n\). Then
\[
b_\sigma=\gamma^{k_\sigma}/\sigma(\gamma)
\]
is fixed by every \(\tau\). Indeed, writing \(\tau(\gamma)=\eta\gamma\),
commutativity gives
\[
\tau(b_\sigma)
 =\frac{\eta^{k_\sigma}\gamma^{k_\sigma}}{\sigma(\eta\gamma)}
 =b_\sigma .
\]
Therefore \(b_\sigma\in k\) and \(b_\sigma^n=a^{k_\sigma-1}\). The roots of
unity fixed by all \(\sigma\) are exactly \(\mu_n(k)\), so
\[
\gcd\bigl(n,\{k_\sigma-1:\sigma\in\operatorname{Gal}(L/k)\}\bigr)=w.
\]
A Bézout relation expresses \(a^w\) as an \(n\)-th power in \(k\), proving
necessity.

Conversely, if \(a^w=b^n\), then \((\gamma^w/b)^n=1\). Thus \(\gamma\) belongs
to \(k(\mu_{nw},b^{1/w})\). The field \(k\) contains \(\mu_w\), so
\(k(b^{1/w})/k\) is cyclic of degree dividing \(w\), and
\(k(\mu_{nw})/k\) is abelian. Their compositum and its Galois subextension
\(L/k\) are abelian. \(\square\)

**Source.** This is Schinzel's theorem. See Hendrik
Lenstra, *Galois Groups of Radical Extensions*, Exercise 4.11, pp. 7–8; the
Kummer background is Theorem 1.1:
<https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf>.
See also A. Schinzel, [*Abelian binomials, power residues and exponential congruences*](https://doi.org/10.4064/aa-32-3-245-274), Acta Arithmetica 32 (1977).

## 3. Every relation reduces to a root test of degree at most six

**Lemma.** For \(K,F,d,w\) in Section 1 and \(a\in K^*\), steps 1–3 decide
membership in \(F^{*d}\).

**Proof.** If \(\gamma^d=a\) in \(F\), its binomial splitting field over \(K\)
lies inside the abelian extension \(F/K\). Schinzel's lemma therefore yields
\(a^w=b^d\) in \(K\), so step 1 cannot discard a genuine relation.

Fix any such \(b\), and let \(m=d/w\). Then \((a/b^m)^w=1\), giving the unique
\(j\) modulo \(w\). If \(\delta^w=b\zeta_d^j\) in \(F\), then
\[
\delta^d=b^m\zeta_d^{jm}=b^m\zeta_w^j=a.
\]
Conversely, if \(\gamma^d=a\) in \(F\), then
\((\gamma^w/b)^d=1\), so \(\gamma^w/b=\zeta_d^\ell\).
Raising to the \(m\)-th power gives
\(\zeta_w^\ell=a/b^m=\zeta_w^j\), hence \(\ell=j+wt\) for some \(t\).
The element \(\delta=\gamma\zeta_d^{-t}\) satisfies
\(\delta^w=b\zeta_d^j\). This is precisely (1). The same argument shows the
answer is independent of the choice of \(b\). \(\square\)

For \(s\ne-3\), only linear or quadratic tests occur. Cubic and sextic tests
occur solely over \(\mathbb Q(\sqrt{-3})\). This uniformly bounded residual
extraction is the substantive simplification over an unrestricted Kummer
relation condition.

## 4. A finite quadratic-field power test

Since \(a^w=(\alpha^e\beta^f)^w\) is an algebraic integer, a solution of
\(b^d=a^w\) is also integral. If \(s=1\), use a signed integer \(d\)-th-root test.

For \(s\ne1\), the norm \(M=N_{K/\mathbb Q}(b)\in\mathbb Z\) must satisfy
\[
M^d=(-c)^{w(e+f)}.                                           \tag{9}
\]
There are at most two possibilities, found by an integer root test and signs.
Since \(s\equiv1\pmod4\), an integral \(b\) has the form
\[
b=(T+u\sqrt s)/2,\quad T,u\in\mathbb Z,\quad T\equiv u\pmod2,
\quad T^2-4M=su^2.                                          \tag{10}
\]

For \(s<0\), necessarily \(M>0\) and \(|T|\le2\sqrt M\). Check each integer
in this range, test whether \((T^2-4M)/s\) is a nonnegative integral square,
and try both signs for \(u\).

For \(s>0\), both conjugates of each of \(\alpha,\beta\) have absolute value
at most \(|c|+2\). Hence both embeddings of a solution obey
\[
|\sigma(b)|\le(|c|+2)^{w(e+f)/d}.
\]
Its trace therefore satisfies
\[
|T|\le B:=2(|c|+2)^{\lceil w(e+f)/d\rceil}.                   \tag{11}
\]
Check every \(T\) in this finite interval in (10).

Every resulting candidate is verified by exact multiplication in \(K\).
The search is complete because it includes the norm and trace of every possible
solution. Since \(e,f<d\), the exponent in (11) is at most \(2w\le12\).
The test leaves no unresolved Diophantine assertion.

## 5. A finite integer search for the bounded-degree test

To avoid even a factorization oracle for (1), here is a direct finite method.
It works for any specified number field and is intended as an effectiveness
proof, not as the fastest implementation.

Construct an integral primitive element \(\theta\) of \(F\), its monic
minimal polynomial \(h\in\mathbb Z[T]\), and the power basis
\(1,\theta,\ldots,\theta^{N-1}\), where \(N=[F:\mathbb Q]\). This is standard
exact primitive-element linear algebra in the explicitly given field
\(K(\zeta_d)\). For example, embed in the cyclotomic field of conductor
\(\operatorname{lcm}(d,|s|)\) when \(s\ne1\), represent \(\sqrt s\) by its
quadratic Gauss sum, and test \(\theta=\zeta_d+t\sqrt s\), \(t=0,1,2,\ldots\),
until its powers span \(F\). The primitive-element theorem guarantees success.

The trace matrix
\[
\mathcal T_{ij}=\operatorname{Tr}_{F/\mathbb Q}(\theta^{i+j}),
\qquad 0\le i,j<N,
\]
is an explicitly known nonsingular integer matrix. Write the right side of (1)
as \(t=\sum a_i\theta^i\). It is integral. Choose an integer \(R\ge1\) bounding
all conjugates of \(\theta\), for instance the Cauchy bound from \(h\), and an
integer
\[
M\ge\max\bigl(1,\sum_i|a_i|R^i\bigr).
\]
If \(\delta^w=t\) with \(\delta\in F\), then \(\delta\) is integral and every
conjugate has absolute value at most \(M\). Thus the integers
\[
z_j=\operatorname{Tr}_{F/\mathbb Q}(\delta\theta^j)
\]
satisfy \(|z_j|\le NMR^j\). Enumerate all integer vectors \(z\) in these ranges,
compute the rational vector \(a=\mathcal T^{-1}z\), form
\(\delta=\sum a_i\theta^i\), and check \(\delta^w=t\) exactly. Every root occurs;
the equality check rejects false candidates.

This proves unconditional finite decidability with exact arithmetic. A practical
implementation instead factors (1), of degree \(w\le6\), over \(F\) and looks
for a linear factor.

## 6. Coherent constants by a two-dimensional lattice

This step can be made exact with at most \(d^2\) choices, without numerical
labels. Let
\[
L=\{(x,y)\in\mathbb Z^2:(x\bmod d,y\bmod d)\in R\}.
\]
It is generated by \((d,0),(0,d)\) and the canonical representatives of \(R\).
Compute an integer basis \(h_1,h_2\) by Hermite normal form. Let \(H\) be the
matrix with these columns. Write
\[
A=H^{-1}\begin{pmatrix}d&0\\0&d\end{pmatrix}\in M_2(\mathbb Z).
\]
For each \(h_i=(x_i,y_i)\), let \(r_i=(x_i\bmod d,y_i\bmod d)\) and put
\[
\lambda_i^0=\delta_{r_i}
 \alpha^{\lfloor x_i/d\rfloor}\beta^{\lfloor y_i/d\rfloor}.
\]
It satisfies \((\lambda_i^0)^d=\alpha^{x_i}\beta^{y_i}\). Try the \(d^2\) pairs
\(\lambda_i=\lambda_i^0\zeta_d^{j_i}\), retaining one with
\[
\lambda_1^{A_{11}}\lambda_2^{A_{21}}=\alpha,
\qquad
\lambda_1^{A_{12}}\lambda_2^{A_{22}}=\beta.                    \tag{H}
\]
This search succeeds: choose any actual roots \(U^d=\alpha,V^d=\beta\).
For \((x,y)\in L\), the monomial \(U^xV^y\) is in \(F\), because it differs
from a known \(d\)-th root in \(F\) by an element of \(\mu_d\subset F\).
The values \(\lambda_i=U^{x_i}V^{y_i}\) are therefore in the searched lists
and satisfy (H).

For every \(r=(e,f)\in R\), write \((a,b)^t=H^{-1}(e,f)^t\in\mathbb Z^2\)
and define \(\kappa_r=\lambda_1^a\lambda_2^b\). These satisfy (3): the lattice
homomorphism \(L\to F^*\), \(ah_1+bh_2\mapsto\lambda_1^a\lambda_2^b\), sends
\((d,0)\) to \(\alpha\) and \((0,d)\) to \(\beta\), precisely the required
carry factors.

Every such coherent assignment is realized by some choice of \(U,V\).
Comparing it to the assignment from actual roots gives a character
\(R\to\mu_d\). Every character of a subgroup of \((\mathbb Z/d)^2\) extends
to the whole group. This follows from the elementary character-extension
property for finite abelian groups; one may extend into the complex roots of
unity, and exponent \(d\) then forces the image into \(\mu_d\).
The extending character is \((e,f)\mapsto\zeta_d^{ae+bf}\), so replacing
\(U,V\) by \(\zeta_d^aU,\zeta_d^bV\) realizes the assignment.

## 7. Proof of the exact group formula

Let \(E=F(U,V)\). It is the splitting field of \(P_{c,d}\).
The numbers \(\alpha,\beta\) are distinct since \(1+4c\ne0\), and are nonzero
since \(c\ne0\); hence the \(2d\) roots are distinct.

Put \(H=\operatorname{Gal}(E/F)\). Each element sends
\((U,V)\) to \((\zeta_d^{t_1}U,\zeta_d^{t_2}V)\), embedding \(H\) in
\(A=(\mathbb Z/d)^2\). A monomial \(U^eV^f\) is fixed by \(H\) precisely when
it is in \(F\), which happens precisely when \((e,f)\in R\).
Thus \(R=H^\perp\) under the perfect pairing
\[
((e,f),(t_1,t_2))\longmapsto\zeta_d^{et_1+ft_2}.
\]
Finite abelian duality gives \(H=R^\perp\) and \(|H|=d^2/|R|\).

For clarity, the monomials \(U^eV^f\) indexed by coset representatives of \(A/R\)
form an \(F\)-basis of \(E\). They span, since all exponents reduce modulo \(d\)
and monomials in one coset differ by a known scalar in \(F\). They are linearly
independent since they are eigenvectors for distinct characters of \(H\).
To prove the latter fact directly, apply a group element to a shortest nonzero
linear relation and subtract a suitable multiple of the original relation:
distinct characters eliminate one term but not all terms, a contradiction.

Every automorphism of \(E/\mathbb Q\) restricts to some
\(\sigma_{\epsilon,u}\in B\), and necessarily sends
\[
U\longmapsto\zeta_d^{t_1}U_\epsilon,\qquad
V\longmapsto\zeta_d^{t_2}V_\epsilon,
\]
where \((U_0,V_0)=(U,V)\), \((U_1,V_1)=(V,U)\).
Applying this map to \(U^eV^f=\kappa_{e,f}\) gives exactly the congruences (6).
This proves necessity.

Conversely, take data satisfying (6). Define a semilinear map on the monomial
basis, applying \(\sigma_{\epsilon,u}\) to coefficients and the displayed
images to \(U,V\). Changing a monomial by a relation from \(R\) respects the
map precisely because of those congruences. Products reduce using only
\(U^d=\alpha,V^d=\beta\) and the scalar relations \(U^eV^f=\kappa_{e,f}\),
all of which are respected. The map is therefore a nonzero field homomorphism
\(E\to E\) fixing \(\mathbb Q\), hence an automorphism. This proves sufficiency
and the exact permutation formula.

Restriction onto \(B\) is surjective, because automorphisms extend through a
finite normal extension. Each fiber has \(|H|\) elements, proving (7).
Finally, the orbits of a splitting-field group on the roots of a separable
polynomial are exactly the root sets of its irreducible factors. \(\square\)

## 8. Direct special cases

For \(c=0\),
\[
P_{0,d}(X)=X^d(X^d-1)=X^d\prod_{e\mid d}\Phi_e(X).
\]
The splitting field is \(\mathbb Q(\zeta_d)\), with group
\((\mathbb Z/d)^\times\). It acts by multiplication on the nonzero-root
exponents; zero is fixed with multiplicity \(d\).

For \(c=-1\), write \(d=2^a3^bq\) with \(\gcd(q,6)=1\). Then
\[
P_{-1,d}(X)=\Phi_6(X^d)=\prod_{e\mid q}\Phi_{6d/e}(X).          \tag{12}
\]
A root has its \(d\)-th power of order six precisely when its own order is
\(6d/e\) for \(e\mid q\). This proves (12), since the roots are simple.
The factor \(\Phi_{6d}\) occurs and every root is a \(6d\)-th root of unity.
The splitting field and group are exactly
\[
\mathbb Q(\zeta_{6d}),\qquad(\mathbb Z/6d)^\times.
\]

## 9. Implementation and checks

In the repository, the function `classify(c,d)` in
`scripts/family_classifications/computations/arithmetic_quadratic_radical.py` implements the trace/norm search, the degree-at-most-six
factor tests, exact coherence checks, base automorphisms and all congruences.
It works with the two seed roots throughout, without calling a general Galois-group routine on \(P_{c,d}\).

The coherent constants are chosen by the exact two-dimensional lattice method
of Section 6. No numerical approximation is used. Every carry identity is also
checked exactly as a diagnostic.

Independent diagnostics compare factor degrees with direct factorization and,
in irreducible degrees at most six, compare the full group order with a separate
Galois-group routine. These are checks for coding mistakes, not a substitute for
the proof.

| \(c\) | \(d\) | \(\lvert R\rvert\) | \([F:\mathbb Q]\) | \(\lvert G\rvert\) | Factor degrees |
|---:|---:|---:|---:|---:|:---|
| 1 | 2 | 1 | 2 | 8 | 4 |
| 1 | 3 | 3 | 4 | 12 | 6 |
| 1 | 4 | 2 | 4 | 32 | 8 |
| -2 | 3 | 1 | 4 | 36 | 6 |
| -7 | 3 | 3 | 2 | 18 | 6 |
| -4 | 2 | 2 | 2 | 4 | 4 |
| -16 | 2 | 4 | 2 | 2 | 2, 2 |
| 2 | 3 | 3 | 2 | 6 | 1, 2, 3 |

The different orders at the same exponent reflect the radical relations and cyclotomic intersections.
