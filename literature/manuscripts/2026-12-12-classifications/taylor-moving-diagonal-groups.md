# The moving half-integral Taylor diagonal

## 1. Two irreducible factors and their groups {#taylor-moving-diagonal-groups-theorem}

For \(m,d\ge1\), set
\[
 B_{s,n}(Y)=\sum_{k=0}^n\frac{(s)_k}{k!}Y^k,\qquad
 R_m(Y)=\frac{B_{-m-1/2,\,2m+1}(Y)}{Y-2}.
\]
The [factorization theorem](half-integral-taylor-powers.html#ffi-thm-taylor-diagonal)
gives exactly two irreducible factors over \(\mathbb Q\),
\[
 B_{-m-1/2,\,2m+1}(X^d)=(X^d-2)R_m(X^d),
 \qquad \deg R_m(X^d)=2md .
 \tag{1}
\]
We determine the group of the residual and the joint group on both
factors. For \(m\ge5\) use the character tests below. For
\(1\le m\le4\) use the [finite construction](#moving-small-groups),
which starts with a field of degree at most \(192\) and works at every
\(d\). In either case the two projections of the joint group give the
individual groups. Its quotient by the product of their kernels gives
the Galois group of the intersection of the two splitting fields.

**Seed action.** Let \(z_i\), \(1\le i\le m\), be the roots of
\(B_{1/2,m}\). Define
\[
 w_i=1-\frac1{z_i},\quad
 x_{i,\epsilon}=\frac2{1+(-1)^\epsilon\sqrt{w_i}},
 \quad \epsilon\in\mathbb F_2 .
\]
The \(x_{i,\epsilon}\) are the roots of \(R_m\). For **every** \(m\)
their Galois group is
\[
\begin{aligned}
 B_m&=\begin{cases}
 A_m&m=2r(r+1),\quad r\in\mathbb Z_{\ge1},\\
 S_m&\text{otherwise},
 \end{cases}
 & H_m&=\mathbb F_2^m\rtimes B_m,\\
 \tau&=(\rho,\sigma)\in H_m,
 &\tau(i,\epsilon)&=(\sigma(i),\epsilon+\rho_i).
\end{aligned}
\tag{2}
\]
The three rational invariants needed are
\[
\begin{aligned}
 c_m&=\frac{\binom{2m}m}{4^m},&
 \lambda&=\prod_{i,\epsilon}x_{i,\epsilon}
      =(-1)^m\frac{16^m}{\binom{2m}m},\\
 \Lambda&=\prod_i w_i=(2m+1)c_m,&
 \Delta&=(-1)^{m(m-1)/2}
       \frac{(1/2)(m+1/2)^{m-1}}{c_m^m}.
\end{aligned}
\tag{3}
\]
Here \(\Delta\) is the discriminant of the monic polynomial with roots
\(z_i\). Thus \(B_m\) acts on pairs and \(H_m\) on the individual roots.

## 2. Explicit arithmetic action for \(m\ge5\) {#moving-affine-action}

Set \(M=2d\), \(s=m\bmod 2\), \(U_M=(\mathbb Z/M\mathbb Z)^\times\).
Use the list \(a=(|\lambda|)\) for the residual and
\(a=(|\lambda|,2)\) for both factors. Write \(r_0\) for its length.
Use the list of characters
\[
 \begin{aligned}
 q_1&=\Lambda,& \gamma_1(\tau)&=(-1)^{\sum_i\rho_i},\\
 q_2&=\Delta,& \gamma_2(\tau)&=\operatorname{sgn}\sigma
           &&\text{only if }B_m=S_m .
 \end{aligned}
\]
Let \(\ell\) be the length of this second list. Exponents on these
lists mean products, for instance \(a^u=\prod_j a_j^{u_j}\).

For a nonzero rational \(v\), write \(D(v)\) for the fundamental
discriminant of \(\mathbb Q(\sqrt v)\), taking \(D(v)=1\) for
squares. If \(|D(v)|\mid M\), let \(\chi_v(h)=(D(v)/h)\)
on \(U_M\). Define \(W=\mathbb F_2^{r_0}\) for even \(d\) and
\(W=\{0\}\) for odd \(d\).

**Rational radicals.** Set
\[
 \mathcal A=\{u\in W:D(a^u)\mid M\},\qquad
 \varepsilon=|\mathcal A|.
\]
Take \(h\in U_M\) and \(t\in(\mathbb Z/d\mathbb Z)^{r_0}\) subject to
\[
 (-1)^{u\cdot t}=\chi_{a^u}(h)\qquad(u\in\mathcal A).
 \tag{4}
\]

**Intersection.** Form
\[
 \mathcal I=\{v\in\mathbb F_2^\ell:
     |D(q^v a^u)|\mid M\ \text{for some }u\in W\},\qquad J=|\mathcal I|.
\]
For each \(v\in\mathcal I\), choose one such \(u_v\) and require
\[
 \prod_j\gamma_j(\tau)^{v_j}
       =(-1)^{u_v\cdot t}\chi_{q^v a^{u_v}}(h).
 \tag{5}
\]
Any choice gives the same condition by (4). Both \(\mathcal A\)
and \(\mathcal I\) are subspaces, so testing bases suffices.

**Root permutations.** Choose \(\beta_{i,\epsilon}^d=x_{i,\epsilon}\)
with \(\prod\beta_{i,\epsilon}=\zeta_{2d}^s|\lambda|^{1/d}\), using a
positive real root of \(|\lambda|\). The index \(j\) records multiplication
by \(\zeta_d^j\), also on the optional block above \(2\), where the
initial radical is positive. Take any \(b_{i,\epsilon}\in\mathbb Z/d\mathbb Z\)
with
\[
 \sum_{i,\epsilon} b_{i,\epsilon}
        \equiv t_1+s\frac{h-1}2\pmod d .
 \tag{6}
\]
The group is the image of all these tuples on the roots by
\[
 \begin{aligned}
 (i,\epsilon,j)&\longmapsto
    (\sigma(i),\epsilon+\rho_i,hj+b_{i,\epsilon}),\\
 (0,j)&\longmapsto(0,hj+t_2)\quad\text{if }r_0=2 .
 \end{aligned}
\]
It has order
\[
 |G|=\frac{|H_m|d^{2m-1+r_0}\varphi(2d)}{\varepsilon J\kappa}.
 \tag{7}
\]
Use \(\kappa=1\) except when \(d\) is even and
\[
 \tau=1,\quad b=0,\quad h=1+d,\quad t_1=sd/2,\quad
 t_2=0\ \text{if present}
\]
passes (4)–(6). In that case use \(\kappa=2\).

## 3. Proof of the group on pairs and individual roots {#moving-seed-proof}

The [two polynomial transformations](half-integral-taylor-powers.html#ffi-the-moving-parameter-diagonal-without-finite-checking)
are
\[
\begin{aligned}
 H^*(W)&=\sum_{k=0}^m(-1)^k\binom{m+1/2}kW^{m-k}
    =(W-1)^mB_{1/2,m}\!\left(\frac1{1-W}\right),\\
 H^*(U^2)&=-2(1+U)^{2m}R_m\!\left(\frac2{1+U}\right).
\end{aligned}
\]
Since \(B_{1/2,m}(0)=1\) and \(B_{1/2,m}(1)=(3/2)_m/m!\ne0\),
each \(w_i\) is different from zero and one. Inverting by
\(U=2/X-1\) proves the parametrization, with
\[
 x_{i,0}+x_{i,1}=x_{i,0}x_{i,1}=4z_i,\qquad
 x_{i,1}=\frac{x_{i,0}}{x_{i,0}-1}.
 \tag{8}
\]
The product identities and the [Taylor discriminant](taylor-local-and-radical-tests.html#taylor-translation)
give (3). Let \(F\) split \(B_{1/2,m}\) and
\(L=F(\sqrt{w_i}:1\le i\le m)\). The
[central-binomial theorem](taylor-central-binomial-powers.html#taylor-central-binomial-powers-theorem)
gives \(B_m\) on the \(z_i\). We prove that the square classes of all
\(w_i\) are independent in \(F\).

For \(m\ge2\) choose a prime \(m<q<2m\), and put \(j=(q-1)/2\).
The [local calculation](taylor-local-and-radical-tests.html#taylor-translation)
gives \(j\) roots with \(v_q(z_i-1)=1/j\) and \(m-j\) roots with
\(v_q(z_i)=-1/(m-j)\). In \(F\) the ramification index is exactly
\(\operatorname{lcm}(j,m-j)\). Hence the normalized valuations of
\(w_i\) are \(k_w=(m-j)/\gcd(j,m)\) on the first set and zero
on the second.

For \(m\ge2^{20}\) the [prime interval lemma](taylor-local-and-radical-tests.html#odd-centre)
with \(P=m+100\), \(A=2m+1\) gives gcd one for \(m-j\),
hence also for \(k_w\). For \(2\le m<2^{20}\),
`verify_moving_diagonal_all_packets.py` sieves the allowed primes
and takes this gcd at each index. The simultaneous checks of these
values and the odd parts in Section 4 use \(2{,}605{,}588\) prime
records. The sole exception for \(k_w\) is \(m=5\), of gcd two.
Here \(1/w_i\) are roots of \(B_{-11/2,5}\) by the Pfaff identity.
Modulo \(31\) its monic normalization factors as
\[
 (Y+22)(Y+27)(Y^3+20Y^2+2Y+10).
\]
The cubic has no root modulo \(31\). The three factor norms
\(9,4,21\), raised to \(45,45,15\) respectively, give \(1,1,-1\).
Thus the [third power of Frobenius](taylor-local-and-radical-tests.html#frobenius-phases)
gives unequal square phases, unchanged by inversion.

Consequently the square-root kernel on the \(w_i\) has a nonconstant
vector in all these degrees. It contains the subspace of vectors of
sum zero, called the augmentation, by
[subtracting permutation conjugates](taylor-signed-norm-groups.html#augmentation-descent).
For \(A_4\) a binary vector of weight two has all six such conjugates,
and one of weight one or three spans the full module under conjugation.

The only possible remaining relation is the product \(\Lambda\).
A Bertrand prime as above occurs once in \(c_m\) and cannot divide
\(2m+1\), an odd number strictly between \(q\) and \(3q\). Thus
\(\Lambda\) is nonsquare over \(\mathbb Q\). If \(B_m=A_m\),
the field \(F\) has no quadratic subfield, including at \(m=4\).
For \(B_m=S_m\) its only one has class \(\Delta\). But
\[
 [\Lambda\Delta]=
 \begin{cases}
 [(-1)^{(m-1)/2}2(2m+1)]&m\text{ odd},\\
 [(-1)^{m/2}c_m]&m\text{ even},
 \end{cases}
\]
which is nonsquare by the valuation at two or at \(q\), respectively.
This excludes the product relation. For \(m=1\), \(w_1=3/2\)
directly. Thus \(L/F\) has full sign kernel, proving (2).

This also recovers irreducibility for \(m\ge2\). Indeed the action
(2) is transitive, and \(v_q(\lambda)=-1\). Taking absolute norms in
\(\beta^d=x_{i,\epsilon}\) forces the relative degree of \(\beta\)
over \(\mathbb Q(x_{i,\epsilon})\) to be \(d\). At \(m=1\)
the monic residual is \(Y^2+8Y-8\). The
[exceptional norm calculation](half-integral-taylor-powers.html#ffi-lem-taylor-small-norms)
handles its powers. The other factor of (1) is Eisenstein at two.

## 4. Relative radicals in odd characteristic {#moving-odd-primes}

Assume \(m\ge5\) through Section 6. For every prime \(p\), define
\[
 N_p=\operatorname{Gal}\bigl(L(\mu_p,x_{i,\epsilon}^{1/p}:i,\epsilon)/
                  L(\mu_p)\bigr)\subseteq\mathbb F_p^{2m}.
\]
It is invariant under \(H_m\), since the common cyclotomic scalar on
conjugation does not affect a vector space. Let
\(P(v)_i=v_{i,0}+v_{i,1}\). We will prove that \(N_p\) contains
the augmentation on all \(2m\) roots.

For odd \(p\) use the primes \(q\) in Section 3. Above a root near
one, the radical \(\sqrt{w_i}\) has valuation \(1/(2j)\).
Above a pole, \(w_i\) is a unit congruent to one so its square roots
are already present locally by Hensel's lemma. One of the corresponding
\(x_{i,\epsilon}\) is a unit, and its mate has valuation
\(-1/(m-j)\) by (8). All extensions are tame since \(2j=q-1\)
and \(m-j<q\). Over the maximal unramified base each root near one together with
the associated \(\sqrt{w_i}\) generates ramification of degree \(2j\),
since this radical has denominator \(2j\) in its valuation and the
extension over the degree-\(j\) root field has degree at most two.
Each pole gives degree \(m-j\). The compositum
therefore has ramification \(\operatorname{lcm}(2j,m-j)\).
The normalized vector in \(L\) has one entry
\[
 -k_x=-\frac{2j}{\gcd(2j,m-j)}
\]
in each of \(m-j\) pairs and zeros elsewhere. Its nonzero value has
the same odd part as \(j/\gcd(j,m)\). The
[central-binomial gcd calculation](taylor-central-binomial-powers.html#central-local-characters)
shows that, except at \((m,p)=(5,3)\), one can take \(p\nmid k_x\).
Extending to \(L(\mu_p)\) preserves this condition.

For the exception, modulo \(13\) the monic normalization of \(R_5\)
factors as \(\prod_{k=1}^{10}(X+k)\). Its cubic phases
\((-k)^4\) in order are
\((1,3,3,9,1,9,9,1,9,3)\).
The involution in (8) pairs the factor indices as
\((1,6),(2,8),(3,9),(4,7),(5,10)\).
The first pair has unequal phases and the five pair-product phases
are \((9,3,1,3,3)\), as checked by `verify_moving_diagonal_m5_p3.py`.

In either case a vector in \(N_p\) has unequal entries in a pair and
a nonconstant image under \(P\). Subtracting a pair flip and conjugating
gives every within-pair difference, hence \(\ker P\). The image
contains the augmentation on the \(m\) pairs by the action of \(B_m\).
Taking its inverse image proves the assertion.

## 5. The square radicals {#moving-square-primes}

Identify \(V=\mathbb F_2^m\) with the span of the independent classes
\([w_i]\) in \(F^\times/F^{\times2}\). Write \(V_0\) for its
augmentation. Consider the square-root kernel for the \(z_i\) over
\(L\). If it failed to contain \(V_0\), its annihilator
\[
 \mathcal R=\{a\in V:\prod_i z_i^{a_i}\in L^{\times2}\}
\]
would contain a nonconstant vector, and hence all of \(V_0\).
Since \(L=F(\sqrt{w_i}:i)\), Kummer duality would give a unique
\(B_m\)-equivariant linear map \(T:V_0\to V\) such that
\[
 \left[\prod_i z_i^{a_i}\right]
       =\left[\prod_i w_i^{T(a)_i}\right]\qquad(a\in V_0)
\]
in the square classes of \(F\). The stabilizer of an unordered pair
is transitive on that pair and its complement. Hence for fixed
\(A,B\in\mathbb F_2\) one has
\[
 T(e_i+e_j)=A(e_i+e_j)+B\sum_{k\ne i,j}e_k .
\]
Summing over a triangle forces \(B=0\). If \(A=0\), all \(z_i/z_j\)
are squares in \(F\), contrary to the
[central-binomial local characters](taylor-central-binomial-powers.html#central-local-characters)
at two. If \(A=1\), all \(z_i-1=z_iw_i\) have the same square class
in \(F\). The kernel on their square roots would then consist only of
constant sign vectors. The [common quadratic twist lemma](gutkin-gegenbauer-groups.html#sel-gu-twist)
applies to the roots \(z_i\) and the function \(Y-1\) because
\(B_m\) is \(A_m\) or \(S_m\), \(m\ge5\). It would give a rational
\(c\ne0\) with \((z_i-1)/c\) square in \(\mathbb Q(z_i)\).

This last possibility is excluded by a place in the root field with
even ramification and odd valuation of \(z_i-1\).

* For \(m\ge7\) choose a prime \(m<q<2m\) with \(q\equiv1\pmod4\).
  Such a prime exists by the [interval estimate](taylor-local-and-radical-tests.html#odd-centre)
  above the cutoff \(2^{20}\), and by the progression check of
  `verify_moving_diagonal_all_packets.py` below it. The primitive
  edge near one has even width \(j=(q-1)/2\) and normalized valuation
  one.
* At \(m=5\) take \(q=7\) and the pole edge of width two,
  with normalized valuation \(-1\).
* At \(m=6\) take \(q=3\). The translated polynomial is proportional
  to \(\sum_{j=0}^6\binom6jY^j/(2j+1)\), with Newton vertices
  \((0,0),(4,-1),(6,0)\). The first edge has width four and gives
  normalized valuation one.

At any of these places a rational number has even valuation. The
contradiction proves that the square-root kernel on the \(z_i\) over
\(L\) contains \(V_0\). It equals \(P(N_2)\) by (8), since four
is a square. A nonzero pair sum means unequal entries, so subtracting
a flip gives a within-pair difference. The argument at the end of
Section 4 now proves the full augmentation claim also at two.

## 6. Descent and the arithmetic tests {#moving-descent}

For \(C=\mathbb Q(\mu_M)\), put
\(K=C(a_j^{1/d}:1\le j\le r_0)\) and \(E=LK\), taking positive
real radicals. The commutator of \(H_m\) is \(V_0\rtimes A_m\).
Indeed commutators of flips and permutations generate \(V_0\), and
\(B_m'=A_m\). This derived group is perfect. The group \(A_m\)
is perfect and its coinvariants on \(V_0\) vanish, since double
transitivity identifies all coordinate differences, and the triangle
identity makes their common class zero.

The group of \(K/\mathbb Q\) is solvable, so \(H_m'\) fixes
\(L\cap K\) and lifts fixing \(K\). As in the
[augmentation descent proof](taylor-signed-norm-groups.html#augmentation-descent),
any quotient of \(N_p\) absorbed by \(E/L(\mu_p)\) has trivial
\(H_m'\)-action. The augmentation on \(2m\) letters has zero
coinvariants for this action. Indeed the simultaneous flip at \(i,k\)
applied to \(e_{i,0}-e_{j,0}\), for distinct \(i,j,k\), gives the
within-pair difference at \(i\) after subtracting. Modulo all such
differences the augmentation is the augmentation on pairs, whose
coinvariants vanish. Thus every prime kernel over \(E\) contains the
augmentation, and equality follows since \(\lambda\) is a \(d\)-th
power there. The [exponent lifting argument](taylor-signed-norm-groups.html#augmentation-descent)
gives
\[
 \operatorname{Gal}\bigl(E(\beta_{i,\epsilon}:i,\epsilon)/E\bigr)
 =\left\{b\in(\mathbb Z/d\mathbb Z)^{2m}:\sum b_{i,\epsilon}=0\right\}.
 \tag{9}
\]

To compute \(K\), note that the valuation of \(|\lambda|\) at a
Bertrand prime is \(-1\), and \(2\) has valuation zero there and one
at two. Thus if \(a^v\) has all valuations divisible by \(d\), then
\(d\) divides every coordinate of \(v\). If \(a^v\) has a \(d\)-th
root in \(C\), its positive root also belongs to \(C\). Its conjugates
are real and differ by roots of unity, so its square is rational.
This forces \(2v\equiv0\pmod d\), leaving exactly the quadratic
relations tested in (4). Kummer duality gives
\([K:C]=d^{r_0}/\varepsilon\). The actions on the radicals by
multipliers \(\zeta_d^{t_j}\) and on \(\mu_M\) by exponent \(h\)
are precisely (4), by this degree count.

The maximal abelian subfield of \(K\) is \(C\) for odd \(d\) and
\(C(\sqrt{a_j}:j)\) for even \(d\). Indeed, enlarge any abelian
subfield by \(C\). The Kummer correspondence generates the resulting
intermediate field by monomials in the positive radicals. Applying the
same real-conjugate and valuation argument to each monomial proves the
claim. On the other side \(H_m/H_m'\) has exactly the independent
characters \(\gamma_j\) as a basis, with fields of classes \(q_j\)
by (2)–(3). Thus the common quadratic classes are precisely those indexed
by \(\mathcal I\), and \(J=[L\cap K:\mathbb Q]\). Matching actions
there gives (5).

If \(N\) is the chosen splitting field, then \(NC=E(\beta_{i,\epsilon}:i,\epsilon)\)
by the product normalization in Section 2 and the optional binomial
block. Acting on that normalization gives (6). By (9) every compatible
action on \(E\) has exactly \(d^{2m-1}\) lifts, accounting for every
tuple. The only elements fixing the actual roots have \(\tau=1\),
\(b=0\), \(h\equiv1\pmod d\), and \(t_2=0\) if present. Substitution
in (6) gives precisely the kernel of size \(\kappa\) in Section 2,
proving (7).

## 7. Every power at the four initial indices {#moving-small-groups}

Let \(1\le m\le4\). Use (2) to construct the seed field
\(L=F(\sqrt{w_i}:i)\) in Section 3. Formula (3) gives these quadratic
classes for its subfields.

| \(m\) | \(B_m\) | \([L:\mathbb Q]\) | Nontrivial quadratic classes |
|---:|:---:|---:|:---|
| \(1\) | \(1\) | \(2\) | \(6\) |
| \(2\) | \(S_2\) | \(8\) | \(-5,30,-6\) |
| \(3\) | \(S_3\) | \(48\) | \(-10,35,-14\) |
| \(4\) | \(A_4\) | \(192\) | \(70\) |

In fact the abelianization of (2) is the product of total flip parity
and \(B_m^{\rm ab}\), by transitivity on the flips. For \(m=2,3\)
the first two listed classes correspond to pair permutation sign and
flip parity, and the third to their product. For \(m=1,4\) the only
quadratic class records flip parity. At \(m=4\) the abelianization
has an additional factor \(A_4/V_4\) of order three.
The [explicit cubic character](taylor-central-binomial-powers.html#central-cubic-character)
has conductor \(63\).

Consequently \(L\) has only the roots of unity \(\pm1\). If it contained
a primitive root of order four or three the table would contain
\(-1\) or \(-3\). For any other odd prime \(p\), the cyclic group of
order \(p-1\) would be an abelian quotient. The sole possibility is
\(m=4,\ p=7\), excluded by the absence of the class \(-7\).

Use the [finite radical and lift construction](taylor-local-and-radical-tests.html#rational-seeds)
with the \(r=2m\) roots \(x_{i,\epsilon}\), or append \(2\) and take
\(r=2m+1\) for the joint group. Make the following substitutions.

1. In \(\Gamma\subseteq H_m\times U_d\), match each quadratic
   character in the table with \(\chi_a(h)\) exactly when
   \(|D(a)|\mid d\). At \(m=4\) and \(63\mid d\), also require the
   action on the three pair partitions of the \(z_i\) to translate
   their labels by \(r_9(h)+r_7(h)\) as in the
   [quartic rule](taylor-central-binomial-powers.html#central-cubic-character).
   These are all the intersections since the abelian quotient is
   elementary of exponent two or \(C_2\times C_3\).
2. For each residue vector \(v\), take \(w=\gcd(d,2)\). Solve
   \(b^d=A_v^w\) in \(L\) with the stated conjugate bound
   \((D_0 B)^{rw}\le(D_0B)^{18}\) for the integral numerator. If
   successful, at even \(d\) perform the one remaining square test
   in \(L(\zeta_d)\). At odd \(d\) no such test is needed.
3. The resulting relation module \(\mathcal R\) gives order
   \(|\Gamma|d^r/|\mathcal R|\) and the
   [basis congruences](taylor-local-and-radical-tests.html#rational-seeds)
   give every permutation.

**Example.** Take \(m=1,d=2\). The monic residual before substitution
is \(Y^2+8Y-8\), with roots \(x_1,x_2\) in \(L=\mathbb Q(\sqrt6)\).
The classes of \(x_1,x_2,2\) in \(L^\times/L^{\times2}\) are independent.
Indeed, \(x_i\) and \(2x_i\) have negative rational norm, and
\(x_1x_2=-8\) and \(2x_1x_2=-16\) are negative in this real field.
Finally \(2\) is nonsquare in \(L\). Thus the joint action has all
three flips and the interchange of the two residual blocks. The
residual group is \(C_2\wr S_2\) of order eight, and the joint group
is \((C_2\wr S_2)\times C_2\) of order sixteen.

The fixed-degree identities, seed discriminants, resolvent and local
computations are also checked by `verify_moving_diagonal_small_indices.py`.
The [verification guide](https://github.com/KhaiHoanMath/polynomial-arithmetic-atlas/tree/main/scripts/family_classifications)
includes the finite sieves and the two exceptional Frobenius checks.
