# Powers of monic polynomials of degree at most three

<span id="cubic-seed-radical-groups-theorem"></span>

Given a monic integral polynomial \(f\) of degree at most three and any \(d\ge 1\), we determine the factors and the Galois action of \(f(X^d)\) over \(\mathbb Q\). The calculation uses the splitting field of \(f\), square and cube tests over a cyclotomic compositum, and explicit linear congruences. The bound on the degrees of the root tests is independent of \(d\). The degree of the cyclotomic field can grow.

The [ternary necklace criterion](ternary-necklace-coefficient-groups.html) and [dyadic necklace classification](dyadic-necklace-integer-groups.html) give two applications. With \(d=1\), the construction is simply the usual classification of polynomials of degree at most three.

## 1. General theorem and the form of the answer

Let \(f\in\mathbb Z[Y]\) be monic of degree at most three. Write its distinct
nonzero roots as \(\alpha_1,\ldots,\alpha_s\), where \(s\le3\), and their
multiplicities as \(m_1,\ldots,m_s\). Let \(m_0\) be the multiplicity of zero.
If \(s=0\), then \(f(X^d)=X^{d\deg f}\), with trivial splitting field and
group; henceforth assume \(s>0\). Put
\[
 L=\mathbb Q(\alpha_1,\ldots,\alpha_s),\quad
 C=\mathbb Q(\zeta_d),\quad E=LC,
 \quad\Gamma=\operatorname{Gal}(E/\mathbb Q).
\]
Sections 2 and 3 construct \(L,E,\Gamma\) explicitly by operations on
polynomials of degree at most three and exact finite-dimensional field arithmetic.

For each \(v=(v_1,\ldots,v_s)\in\{0,\ldots,d-1\}^s\), perform the bounded-degree
test of Section 4 on
\[
 A_v=\prod_{i=1}^s\alpha_i^{v_i}.
\]
Let \(R\subseteq(\mathbb Z/d)^s\) be the passing vectors. The test returns
\(r_v\in E\) with \(r_v^d=A_v\) for each of them. Form
\[
 \Lambda=\{v\in\mathbb Z^s:v\bmod d\in R\}.
\]
Using any integer basis of \(\Lambda\), Section 5 constructs a multiplicative
map
\[
 \lambda:\Lambda\longrightarrow E^*,\qquad
 \lambda(v)^d=\prod_i\alpha_i^{v_i},\qquad
 \lambda(de_i)=\alpha_i.                                      \tag{1}
\]
Each \(\tau\in\Gamma\) is recorded as a compatible pair \((\sigma,u)\), with
\(\tau(\alpha_i)=\alpha_{\sigma(i)}\) and
\(\tau(\zeta_d)=\zeta_d^u\). Define
\((P_\sigma v)_j=v_{\sigma^{-1}(j)}\). For each lattice basis vector set
\[
 \zeta_d^{q_\tau(v)}
   =\frac{\tau(\lambda(v))}{\lambda(P_\sigma v)}.              \tag{2}
\]
This is a \(d\)-th root of unity, so its exponent is obtained by a finite
comparison with the powers of \(\zeta_d\).

**Theorem 1.** The exact Galois group \(\mathcal G_{f,d}\) of
\(f(X^d)\) over \(\mathbb Q\) consists of the tuples
\((t,\sigma,u)\) satisfying
\[
 \boxed{\begin{aligned}
   &(\sigma,u)\in\Gamma,\qquad t\in(\mathbb Z/d)^s,\\
   &\sum_i v_i t_i\equiv q_\tau(v)\pmod d.
 \end{aligned}}                                             \tag{3}
\]
The last congruence is imposed for every chosen lattice basis vector \(v\).
Its faithful permutation action on the distinct nonzero roots is
\[
 (i,j)\longmapsto(\sigma(i),\ uj+t_i),
 \qquad 1\le i\le s,\quad j\in\mathbb Z/d.                    \tag{4}
\]
Its order and relative Kummer kernel are
\[
 \boxed{\begin{aligned}
 |\mathcal G_{f,d}|&=|\Gamma|\frac{d^s}{|R|},\\
 \operatorname{Gal}(\operatorname{Split}(f(X^d))/E)&=R^\perp.
 \end{aligned}}                                              \tag{5}
\]
This specifies the full arithmetic extension class, as well as its order.
It does not assume that the extension by \(\Gamma\) is a semidirect product.

Choose \(x_i^d=\alpha_i\) compatibly with (1). For every orbit \(\mathcal O\)
of (4), put
\[
 P_{\mathcal O}(X)=
   \prod_{(i,j)\in\mathcal O}(X-\zeta_d^j x_i).
\]
These are precisely the distinct monic irreducible factors over \(\mathbb Q\).
The multiplicity \(m_{\mathcal O}=m_i\) is constant on an orbit, and
\[
 \boxed{f(X^d)=X^{m_0d}
          \prod_{\mathcal O}P_{\mathcal O}(X)^{m_{\mathcal O}}.} \tag{6}
\]
Thus reducible and repeated cubic seeds are included, with no squarefree
hypothesis hidden in the statement.

## 2. The seed field is completely classified in degree at most three

Factor \(f\) over \(\mathbb Q\); this requires only degrees at most three.
The action \(G=\operatorname{Gal}(L/\mathbb Q)\) is one of the following
explicit permutation groups.

* If every distinct root is rational, \(G=1\).
* If there is an irreducible quadratic factor, \(G=C_2\), interchanging its
  two roots and fixing every rational root.
* If the cubic is irreducible, its discriminant \(\Delta\) is nonzero.
  The group is \(A_3=C_3\) if \(\Delta\) is a rational square, and \(S_3\)
  otherwise.

For the last assertion, an irreducible cubic has a transitive subgroup of
\(S_3\), hence either \(A_3\) or \(S_3\). The Vandermonde product changes
sign under exactly the odd permutations, proving the discriminant criterion.
An irreducible cubic splitting field is constructed by adjoining one root
and then a square root of its discriminant. Hence \([L:\mathbb Q]\le6\).
Repeated irreducible factors of degree at least two cannot occur in degree
at most three, so repeated roots introduce no additional seed fields.

The full group of roots of unity in \(L\) has order
\[
 w_0=\begin{cases}
 4,&L\text{ contains }\mathbb Q(i),\\
 6,&L\text{ contains }\mathbb Q(\sqrt{-3}),\\
 2,&\text{otherwise}.
 \end{cases}                                                 \tag{7}
\]
These alternatives are disjoint. For \(S_3\), the only nontrivial abelian
subfield is \(\mathbb Q(\sqrt\Delta)\); for a quadratic seed field use that
field itself. A cyclic cubic field is totally real, since complex conjugation
would otherwise have order two in its group. These observations prove (7):
any cyclotomic subfield is abelian, and an abelian subfield of an \(S_3\)
extension has degree at most two. For the test below put
\[
 w=|\mu_d(L)|=\gcd(d,w_0),\qquad h=d/w.                        \tag{8}
\]
Thus \(w\in\{1,2,3,4,6\}\).

## 3. The cyclotomic compositum and its explicit automorphisms

Start with the explicit field \(C=\mathbb Q[Z]/(\Phi_d(Z))\), choosing its
standard root \(\zeta_d\). Construct \(E\) using the seed-field generators
of Section 2: adjoin one root of the irreducible cubic and then, if required,
a square root of its discriminant; in the reducible case, adjoin a root of
the irreducible quadratic, if one exists. Equivalently, factor and adjoin
roots until the seed splits. This requires factorizations of degrees at most three.
The tower has relative degree at most six over \(C\). Its multiplication
table gives exact arithmetic throughout.

There is a fully explicit compatibility test for every pair
\((\sigma,u)\in G\times(\mathbb Z/d)^\times\). Choose a primitive element
\[
 \theta=b\zeta_d+\sum_i b_i\alpha_i,\qquad b,b_i\in\mathbb Q.
\]
One can find it by enumerating rational coefficients until its powers span
\(E\); this is a finite rank test and terminates by the primitive element
theorem. Linear algebra computes its minimal polynomial \(p_\theta\) and
polynomials \(Z,A_i\in\mathbb Q[T]\) with
\[
 \zeta_d=Z(\theta),\qquad\alpha_i=A_i(\theta).
\]
For the proposed pair form
\[
 \theta'=b\zeta_d^u+\sum_i b_i\alpha_{\sigma(i)}.
\]
Retain the pair exactly when
\[
 \begin{aligned}
 p_\theta(\theta')&=0,\\
 Z(\theta')&=\zeta_d^u,\\
 A_i(\theta')&=\alpha_{\sigma(i)}.
 \end{aligned}                                              \tag{9}
\]
The last identity is tested for every \(i\).
All are finite equality tests in a specified field. Every retained pair
induces the automorphism \(\theta\mapsto\theta'\), and every automorphism
occurs. This is the promised explicit description of \(\Gamma\). Its action
on every coefficient needed in (2) is evaluation at \(\theta'\).

For most cubic seeds this reduces to a simple conductor constraint. If
\(G=S_3\), let \(D\) be the fundamental discriminant of
\(\mathbb Q(\sqrt\Delta)\). Then \(\Gamma\) is all of
\(S_3\times(\mathbb Z/d)^\times\), unless \(|D|\mid d\); in that case
retain precisely the pairs with
\[
 \operatorname{sgn}(\sigma)=\chi_D(u).                       \tag{10}
\]
The same quadratic-character rule applies for \(G=C_2\). For \(G=1\),
\(\Gamma=(\mathbb Z/d)^\times\). For \(G=C_3\), the intersection of \(L\)
with \(C\) is either \(\mathbb Q\) or \(L\): factoring the seed cubic over
\(C\) decides which, and (9) explicitly identifies the action in the latter
case. Thus no unknown field intersection or unknown group remains in (3).

## 4. Every power relation has a bounded-degree decision

For each \(A=A_v\), proceed as follows.

1. Determine whether \(b^d=A^w\) has a solution \(b\in L\), by the finite
   procedure given below. If it has none, the vector fails.
2. Choose any such \(b\). Since \((A/b^h)^w=1\), write
   \(A/b^h=\zeta_w^j\), with \(\zeta_w=\zeta_d^h\), and set
   \(z=b\zeta_d^j\).
3. Test whether \(z\) is a \(w\)-th power in \(E\). If so, return a root
   \(r\in E\) with \(r^w=z\). Then \(r^d=A\), and the vector passes.

Step 3 uses only square and cube tests. For \(w=4\), take two successive
square roots; because \(i\in E\), the choice of the first square root
cannot affect whether the second extraction succeeds. For \(w=6\), test
both \(u^2=z\) and \(v^3=z\); then \((v^2/u)^6=z\). The cases
\(w=1,2,3\) are immediate. Each test is exact factorization of a polynomial
of degree at most three over the known field \(E\).

### 4.1. The abelian radical lemma {#abelian-radicals}

Let \(F/K\) be finite abelian, containing \(\mu_d\), and suppose
\(r^d=A\in K^*\). Write
\[
 \sigma(\zeta_d)=\zeta_d^{\chi(\sigma)},\qquad
 \sigma(r)=\zeta_d^{f(\sigma)}r.
\]
Commutativity of the automorphisms yields
\[
 (\chi(\sigma)-1)f(\tau)
  =(\chi(\tau)-1)f(\sigma)\pmod d.                           \tag{11}
\]
Put \(w=|\mu_d(K)|\). Counting the roots of unity fixed by every automorphism
shows
\[
 w=\gcd\bigl(d,\chi(\sigma)-1:\sigma\in\operatorname{Gal}(F/K)\bigr).
\]
Choose integer Bézout coefficients expressing this gcd, and let
\(B=\sum_\sigma b_\sigma f(\sigma)\) be the same linear combination of
the cocycle values. Equation (11) gives
\(wf(\tau)=(\chi(\tau)-1)B\pmod d\). Hence
\[
 b=r^w\zeta_d^{-B}\in K,\qquad b^d=A^w.                     \tag{12}
\]
This proves the required direction of the abelian-binomial theorem directly.

Apply it to \(E/L\), which is abelian as a cyclotomic base extension. If
\(A=r_0^d\) in \(E\), Step 1 must succeed. For any chosen \(b\) in that
step, write \(r_0^w/b=\zeta_d^\ell\). Taking \(h\)-th powers gives
\(\ell\equiv j\pmod w\). Thus \(\ell=j+wk\), and
\[
 (r_0\zeta_d^{-k})^w=b\zeta_d^j.
\]
Step 3 succeeds as well. Conversely its returned root satisfies \(r^d=A\).
This proves necessity, sufficiency, and independence of the auxiliary choices.

### 4.2. A finite root test inside the fixed-degree field {#bounded-search}

Write \(f(Y)=Y^n+a_{n-1}Y^{n-1}+\cdots+a_0\), with \(n\le3\), and put
\(B=2+\max_j|a_j|\). Every root of \(f\), in every embedding, has absolute
value strictly less than \(B\). A solution of \(b^d=A_v^w\) is an algebraic
integer and satisfies
\[
 |\sigma(b)|<B^{sw}\le B^{18}                               \tag{13}
\]
for every embedding of \(L\). The key point is that \(0\le v_i<d\), so
\(d\) cancels out of this bound.

Its minimal polynomial has some degree \(1\le q\le[L:\mathbb Q]\le6\),
and its coefficient of degree \(q-j\) has absolute value at most
\[
 {q\choose j}B^{swj}.                                      \tag{14}
\]
Enumerate every monic integer polynomial of degree \(q\le6\) satisfying
these finite bounds. Factor each over \(L\), retain its linear roots, and
check \(b^d=A_v^w\) by exact field multiplication. All these factorizations
have degree at most six in a field of degree at most six. Every genuine
solution occurs in the list by (13)–(14). This is a terminating elementary
number-field procedure; it asserts no efficiency bound. Crucially, both the
factorization degrees and the enumeration bound are independent of the
unbounded input exponent \(d\).

This establishes the promised uniform reduction: fixed-degree arithmetic in
\(L\), square/cube tests in \(E\), and finite congruences. It is substantially
more specific than an instruction to compute the Galois group of a degree-
\(3d\) polynomial by a general algorithm.

## 5. Coherent relations and proof of the exact group {#coherent-relations}

Choose an integer basis \(v^{(1)},\ldots,v^{(s)}\) of \(\Lambda\), for example
by Hermite normal form. The returned relation roots and multiplication by
powers of the \(\alpha_i\)'s give \(r_j\in E\) with
\(r_j^d=\prod_i\alpha_i^{v_i^{(j)}}\). Express
\(de_i=\sum_j m_{ij}v^{(j)}\). The ratios
\(\prod_jr_j^{m_{ij}}/\alpha_i\) are in \(\mu_d\). Replace each \(r_j\)
by \(r_j\zeta_d^{t_j}\) and solve the resulting \(s\) linear congruences
making every ratio one. Define \(\lambda\) multiplicatively on the basis.

These congruences are always solvable. Indeed, choose arbitrary roots
\(x_i^d=\alpha_i\) in an algebraic closure. If \(v\in\Lambda\), then the
monomial \(\prod_i x_i^{v_i}\) lies in \(E\), since its \(d\)-th power has
a \(d\)-th root in \(E\) and the quotient of two such roots is in
\(\mu_d\subset E\). These monomials provide one coherent choice. Any two
choices differ by a character of \(R\), and that character extends to
\((\mathbb Z/d)^s\). To justify extension, extend a character to the divisible
group \(\mathbb Q/\mathbb Z\) one cyclic generator at a time; because the
ambient group has exponent dividing \(d\), the image is still in \(\mu_d\).
Consequently every coherent choice is obtained by relabeling the \(x_i\)'s.

Let \(M=E(x_1,\ldots,x_s)\). It is exactly the splitting field of
\(f(X^d)\). Conversely the nonzero roots of \(f(X^d)\) recover their seed
roots and their ratios recover \(\mu_d\), so no extra field was introduced.
Kummer duality gives
\[
 \operatorname{Gal}(M/E)=R^\perp,\qquad[M:E]=d^s/|R|.          \tag{15}
\]
An automorphism over \(\tau=(\sigma,u)\in\Gamma\) has
\(x_i\mapsto\zeta_d^{t_i}x_{\sigma(i)}\). Applying it to the basis relations
(1) gives exactly (2)–(3). Every \(\tau\) has a lift, since \(M/\mathbb Q\)
is Galois; all solutions of (3) differ from one lift by precisely \(R^\perp\).
This proves sufficiency of every displayed congruence and rules out hidden
relations. Equations (4)–(6) now follow from elementary Galois theory.


To compute an orbit product explicitly, expand it in the symbols \(x_i\). Reduce each exponent modulo \(d\) and each remaining monomial modulo the relations in \(\Lambda\) using (1). Monomials representing distinct cosets of \(R\) have different characters under \(R^\perp\), hence are linearly independent over \(E\). The coefficients of a full orbit product are invariant, so only the trivial coset can contribute. Their resulting values in \(E\) are fixed by \(\Gamma\) and therefore rational. This gives the factors without factoring the composed polynomial as an intermediate step.

## Sources

[Lenstra, *Galois Groups of Radical Extensions*](https://websites.math.leidenuniv.nl/algebra/Lenstra-Radical.pdf), Theorem 1.1, supplies Kummer duality. Exercise 4.11 states [Schinzel's abelian binomial theorem](https://doi.org/10.4064/aa-32-3-245-274). Section 4.1 proves directly the implication needed here. The compatibility test in Section 3 also gives an alternative to the conductor test.
