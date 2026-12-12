# Radical extensions of polynomials with positive roots

## A permutation formula for power substitutions {#positive-root-radical-groups-theorem}

The [Laguerre theorem for thirds and quarters](laguerre-third-quarter-groups.html),
the [positive Gegenbauer theorem](gegenbauer-positive-power-groups.html)
and the [Legendre theorem](legendre-unshifted-power-groups.html)
all have a common arithmetic step. There are two possible sources of
quadratic constraints. The product of the chosen radicals gives a radical
of the rational norm, and the permutation of the original roots acts on
the square root of the discriminant. Their interaction matters even if
neither square root belongs to the cyclotomic field.

Let \(f\in\mathbb Q[Y]\) be monic and irreducible, of degree \(r\), with
distinct positive roots \(x_i\). Write \(L\) for its splitting field,
\(H\) for its Galois group on the roots, \(\lambda=\prod_i x_i\) and
\(\Delta=\operatorname{disc}(f)\). Assume that
\(\gcd_q |v_q(\lambda)|=1\), the gcd being over rational primes.
For any positive rational \(a\), write \(D(a)\) for the fundamental
discriminant of \(\mathbb Q(\sqrt a)\), with \(D(a)=1\) for a square.
When \(D(a)\mid M\), the Kronecker character
\(\chi_a(h)=\left(\frac{D(a)}{h}\right)\) on
\(U_M=(\mathbb Z/M\mathbb Z)^\times\) describes the action on
\(\sqrt a\).

**Theorem.** Suppose that one of the following conditions holds.

1. The group is \(S_r\) with \(r\ge3\), \(A_r\) with \(r\ge5\),
   or \(C_3\) with \(r=3\). For each prime \(p\), every relation
   \[
   \prod_i x_i^{a_i}\in L^{\times p}
   \quad\Longrightarrow\quad
   a_1\equiv\cdots\equiv a_r\pmod p
   \tag{1}
   \]
   has the indicated form.
2. \(r=2\), the quadratic fields \(\mathbb Q(\sqrt\lambda)\)
   and \(L\) are distinct, and \(x_1/x_2\) is not a \(p\)-th power
   in \(L\) for any odd prime \(p\).
3. \(r=1\).

Fix \(e\mid M\), and put \(C=\mathbb Q(\mu_M)\). Then \(f(X^e)\)
is irreducible over \(\mathbb Q\). Denote the group of its splitting
field enlarged by \(C\) over \(\mathbb Q\) by
\(\mathscr G(e,M;H,\lambda,\Delta)\), specifying the conductor and
character of \(L\) as additional data in the cyclic cubic case.
On \(x_i^{1/e}\zeta_e^j\), with the positive real choices, and on
\(\mu_M\), the action is
\[
(i,j)\longmapsto(\sigma(i),hj+u_i),
\qquad \zeta_M\longmapsto\zeta_M^h,
\tag{2}
\]
where \(\sigma\in H\), \(h\in U_M\), \(u_i\in\mathbb Z/e\mathbb Z\).
When \(M=e\) the action on the roots alone is faithful.
Put \(s=\sum_i u_i\). Impose just the following conditions.

* If \(2\mid e\) and \(D(\lambda)\mid M\), require
  \((-1)^s=\chi_\lambda(h)\).
* If \(H=S_r\) with \(r\ge2\), impose the applicable sign rule
  \[
  \begin{aligned}
  \operatorname{sgn}\sigma&=\chi_\Delta(h)
    &&\text{if } D(\Delta)\mid M,\\
  \operatorname{sgn}\sigma&=(-1)^s\chi_{\Delta\lambda}(h)
    &&\text{if }D(\Delta)\nmid M,\;2\mid e,\;D(\Delta\lambda)\mid M.
  \end{aligned}
  \tag{3}
  \]
  If neither test succeeds, the sign is unrestricted.
* If \(H=C_3\), let \(c_L\) denote the conductor of \(L\), and let
  \(\ell:U_{c_L}\to\mathbb Z/3\mathbb Z\) be a character cutting out
  \(L\). Label the three roots so that if \(c_L\mid M\) one has
  \(\sigma(i)=i+\ell(h)\). Otherwise \(\sigma\) is unrestricted.
  No extra test is required for \(H=A_r\), \(r\ge5\).

Let \(\eta=2\) if the first condition is imposed and \(1\) otherwise.
Let \(c=2\) if a sign rule is imposed, \(3\) if a cubic rule is imposed,
and \(1\) otherwise. The order is
\[
|\mathscr G|=\frac{|H|e^r\varphi(M)}{\eta c}.
\tag{4}
\]

## Rational radicals and the intersection with the original field {#rational-radicals}

Put \(K=C(\lambda^{1/e})\). A rational number with primitive prime
valuations has an irreducible binomial \(X^b-\lambda\) for every
positive \(b\). Indeed, if a root has degree \(t\), taking its norm
forces \(b\mid tv_q(\lambda)\) for every \(q\), and hence \(b\mid t\).
The positive radical of degree \(b>2\) cannot be in an abelian extension
of \(\mathbb Q\). Its field would be normal and real despite having
nonreal conjugates. The same norm argument applied first over
\(\mathbb Q(x_i)\), then to \(\mathbb Q\), gives
\[
\operatorname N_{\mathbb Q(x_i^{1/e})/\mathbb Q}(x_i^{1/e})^e
=\lambda^{[\mathbb Q(x_i^{1/e}):\mathbb Q(x_i)]},
\]
so the indicated relative degree is \(e\). This proves irreducibility.

The group of \(K/C\) embeds into the cyclic translations of
\(\lambda^{1/e}\) by \(\mu_e\). If its order is \(t\), then
\(\lambda^{1/(e/t)}\in C\), so \(e/t\) is at most two.
By the quadratic conductor criterion, \(t=e/\eta\). On the positive
radical and \(\mu_M\) the group over \(\mathbb Q\) thus consists of
\[
(k,h)\in(\mathbb Z/e\mathbb Z)\rtimes U_M,\qquad
(-1)^k=\chi_\lambda(h)\ \text{when }\eta=2.
\tag{5}
\]
Indeed this constraint is necessary and gives exactly the field degree.

The maximal abelian subfield of \(K\) is \(C\) for odd \(e\)
and \(C(\sqrt\lambda)\) for even \(e\). To see this, enlarge
any abelian subfield by \(C\). The intermediate fields over \(C\)
are generated by positive rational radicals, by cyclic correspondence.
The preceding argument restricts the degree of such a radical over
\(\mathbb Q\) to one or two.

Every totally real normal subfield of \(K\) is abelian. In (5)
complex conjugation is \((0,-1)\). Its commutator with \((k,h)\)
is translation by \(-2k\). An arbitrary commutator is translation by
\((1-h')k+(h-1)k'\) for two pairs \((k,h),(k',h')\).
Using odd integral representatives of the units when \(e\) is even,
or inverting two modulo \(e\) when \(e\) is odd, shows that killing
complex conjugation and all its conjugates kills every commutator.
This argument still applies after enlarging \(M\).

Thus \(L\cap K\) is abelian. For \(S_r\), \(r\ge2\), the only possible
nontrivial abelian subfield of \(L\) is \(\mathbb Q(\sqrt\Delta)\).
It lies in \(C\) precisely in the first case of (3), and lies in
\(C(\sqrt\lambda)\) but outside \(C\) precisely in the second case
when \(e\) is even. For the cyclic cubic, an extension of \(C\) of
degree at most two cannot add a cubic subfield, so the intersection
is nontrivial exactly when \(c_L\mid M\). For \(A_r\), \(r\ge5\),
perfectness excludes every nontrivial abelian intersection. This proves
\([LK:\mathbb Q]=|H|e\varphi(M)/(\eta c)\).

## Relations over cyclotomic extensions {#cyclotomic-descent}

Let \(F=LC\). For an odd prime \(p\), a non-\(p\)-th power \(a\in L^\times\)
cannot become a \(p\)-th power in \(F\). Otherwise a root of
\(X^p-a\) would generate a normal extension of \(L\) of degree \(p\),
since \(F/L\) is abelian. Its degree follows by taking the norm of that
root and using Bézout if the degree were smaller than \(p\). Normality
would force it to contain \(\mu_p\), impossible because
\([L(\mu_p):L]\) divides \(p-1\) and is greater than one by total
reality. Thus (1) persists over \(F\) at all odd primes. For \(r=2\)
it holds at odd primes by dividing a relation by its conjugate, using
the hypothesis on the root ratio.

For \(p=2\) and \(r\ge3\), put \(T=L(\sqrt{x_i}:1\le i\le r)\).
By Kummer duality, (1) says that
\(\operatorname{Gal}(T/L)\subseteq\mathbb F_2^r\) contains the
sum-zero subspace. Its quotient \(\operatorname{Gal}((T\cap F)/L)\)
has trivial \(H\)-action, since
\(\operatorname{Gal}(F/L)\) is central in the subgroup of \(H\times U_M\).
But the sum-zero subspace has zero coinvariants. For a doubly transitive
group all ordered coordinate differences become a single class \(a\)
in the quotient, and the triangle identity forces \(a+a=a\).
For \(C_3\) on three points the same proof works in characteristic
two since the differences are indexed by *unordered* pairs.
Thus the sum-zero subspace survives over \(F\), proving (1) there.

## Adjoining the rational norm and passing to every exponent {#norm-descent}

Let \(E=LK=F(\lambda^{1/e})\). For any odd prime \(p\mid e\),
\(\lambda\) is not a \(p\)-th power in \(L\) by total reality and
normality of \(L/\mathbb Q\), hence neither in \(F\). Thus the
cyclic extension \(E/F\) has unique degree-\(p\) subextension
\(F(\lambda^{1/p})\). Kummer duality shows that the new \(p\)-th
power classes are generated by \(\lambda\). Subtracting a diagonal
vector proves (1) over \(E\).

Suppose \(2\mid e\) and \(r\ge3\). If \(\lambda\) is nonsquare
in \(F\), the same argument works with \(p=2\). If it is a square
and \(4\nmid e\), the extension \(E/F\) has odd degree. When
\(4\mid e\), the element \(\lambda\) cannot be a fourth power in
\(F\). Its fourth-root splitting field has dihedral group \(D_4\)
of order eight by (5) with \(e=M=4\). But the commutator subgroup of
\(\operatorname{Gal}(F/\mathbb Q)\) projects isomorphically onto \(H'\)
because the first projection onto \(H\) is surjective and the second
target is abelian.
Here \(H'\) is trivial or an alternating group of degree at least three,
so it has no quotient of order two. This excludes a dihedral quotient.

Hence the only possible new square class in this last case is
\(\sqrt\lambda\). Suppose \(\prod x_i^{a_i}\) has this class over
\(F\). Comparing it with a conjugate gives the relation
\(a-\sigma a\) modulo two over \(F\), since \(-1\) is a square in
\(F\). By (1) this difference is diagonal. A transposition in \(S_r\)
or a three-cycle in \(A_r\), \(r\ge5\), has a fixed coordinate,
so the difference vanishes. In the cyclic cubic case the difference
has sum zero whereas the nonzero diagonal does not. The listed elements
generate \(H\), so \(a\) is diagonal.

For the quadratic case, the product of the roots is nonsquare in \(L\)
by the field hypothesis. Neither root can be a square in \(L\), by
taking its norm. The two square classes are therefore independent
in \(L\), and the splitting field of \(f(X^2)\) is totally real with
group \(C_2\wr S_2\simeq D_4\). If either root became square in
\(E\), normality would place this whole field inside \(E\). But \(L\)
is quadratic, so \(E\) is contained in a field of the form \(K\)
with a larger cyclotomic modulus. Its totally real normal subfields
are abelian, a contradiction. Thus also in degree two only diagonal
relations can occur.

For each \(p\mid e\), the diagonal itself is a relation over \(E\).
Given an \(e\)-th power relation on the \(x_i\), reduce its exponents
modulo \(p\) and subtract a diagonal relation. All exponents are now
divisible by \(p\). Dividing them by \(p\) gives an \((e/p)\)-th power
relation, since every element of \(\mu_p\) is an \((e/p)\)-th power in
\(\mu_e\). Induction on \(e\), keeping \(E\) fixed, proves that the
relation module modulo \(e\) is exactly the diagonal. Consequently
\[
\operatorname{Gal}\bigl(E(x_i^{1/e}:1\le i\le r)/E\bigr)
=\{u\in(\mathbb Z/e\mathbb Z)^r:\textstyle\sum_i u_i=0\}.
\tag{6}
\]
The degree is \(e^{r-1}\), also valid for \(r=1\). The positive radical
product gives \(\lambda^{1/e}\), hence the translation parameter \(k\)
in (5) is \(\sum_i u_i\). Conditions (2) and (3) are necessary by
restriction to the subfields. The count using (6) gives (4), proving
that every allowed permutation occurs.

## Verifying the relation hypothesis {#relation-witnesses}

A normalized valuation vector with some coordinates \(1\) and the
rest zero, or its negative, suffices for (1) when \(r\ge3\).
Indeed \(S_r\) and \(A_r\) act transitively on subsets of fixed size
in the stated degrees. The cyclic cubic acts transitively on proper
nonempty subsets of either fixed size as well. Subtracting the
valuations of two conjugate relations gives \(a_i-a_j=0\bmod p\)
for any pair of indices.

There is a useful alternative at a prime of good reduction. Suppose
\(q\equiv1\bmod p\) is prime and the polynomial with roots \(c x_i\),
\(c\in\mathbb Q^\times\) a \(q\)-unit, is monic, \(q\)-integral
and squarefree modulo \(q\), with nonzero constant term there.
Let \(D\) be the lcm of the irreducible factor degrees. For a monic
factor \(g\) of degree \(b\), the phase of the \(D\)-th power of
Frobenius on a \(p\)-th root of the corresponding \(x_i\) is
\[
\left((-1)^b g(0)c^{-b}\right)^{(q-1)D/(pb)}\pmod q.
\tag{7}
\]
Indeed Frobenius to the power \(b\) acts on that radical by the
\((q^b-1)/p\)-th power of the root, equal to its residue-field norm
to the power \((q-1)/p\). This phase is in \(\mu_p\subseteq\mathbb F_q\).
The \(D\)-th power therefore fixes all roots and \(\mu_p\) and gives
(7). If \(H=S_r\) and these phases are not all equal, subtracting a
transposition conjugate gives one nonzero coordinate difference.
Conjugation generates every difference, so Kummer duality gives (1).
The same argument applies to a nonconstant normalized valuation vector
modulo \(p\). Extension by \(\mu_p\) scales valuations by a ramification
index dividing \(p-1\), which is invertible modulo \(p\).

The duality used throughout is [Lenstra, *Galois Groups of Radical
Extensions*, Theorem 1.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf),
restricted to the subgroup generated by the stated radicands.
