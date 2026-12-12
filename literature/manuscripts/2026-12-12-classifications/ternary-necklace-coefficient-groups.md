# Ternary necklaces and cubic trinomials under every power

<span id="ternary-necklace-coefficient-groups-theorem"></span>

Let \(a,c\) be integers with \(4\nmid a\), \(|c|>1\), and
\[
 h(c)=\gcd_{p\mid c}v_p(|c|)\in\{1,2,4,8,\ldots\}.
\]
For every integer \(d\ge1\) put
\[
 f(Y)=Y^3+aY-c,\qquad F_{a,c,d}(X)=f(X^d).
\]
For \(a=-1\), taking \(d=3^{r-1}u\) gives the necklace numerator at \(3^r\) evaluated at \(X^u\), minus the level \(c\).

## The criterion and the group

**Theorem.** Over \(\mathbb Q\), \(F_{a,c,d}\) is irreducible if and only if \(c\ne t^3+at\) for every integer \(t\).

In all cases first compute the seed group and its compatibility with \(\mu_d\) using [the degree-three classification](cubic-seed-radical-groups.html). For each distinct seed root \(\alpha_i\), label its preimages by \((i,j)\), \(j\in\mathbb Z/d\mathbb Z\). The exact group consists of
\[
(i,j)\longmapsto(\sigma(i),uj+t_i),
\qquad
\sum_i v_i t_i\equiv q_{(\sigma,u)}(v)\pmod d.
\]
Here \((\sigma,u)\) ranges over the compatible actions on the seed roots and roots of unity. Use the [power test](cubic-seed-radical-groups.html#abelian-radicals) to construct the relation lattice and its [coherent basis values](cubic-seed-radical-groups.html#coherent-relations) to compute \(q\). Impose the congruence on each basis vector \(v\). The irreducible factors are precisely the orbit products, with their seed multiplicities. These prescriptions terminate for every \(a,c,d\).

## Proof and exceptional seeds

For the specific seed \(Y^3+aY-c\), a rational root is an integer \(t\) with
\(c=t^3+at\). Thus its cubic is irreducible exactly when no such integer
exists. Under the stated hypotheses, an irreducible seed remains
irreducible after every power substitution. Here is the complete short proof.

Let \(\alpha\) be a root and \(K=\mathbb Q(\alpha)\). Its norm is \(c\).
If \(\alpha=\beta^\ell\) for an odd prime \(\ell\), integrality of \(\beta\)
and its norm imply that \(\ell\mid h(c)\), impossible because \(h(c)\) is
a power of two. If \(\alpha=\beta^2\), write the minimal polynomial of the
integral cubic element \(\beta\) as \(Y^3+uY^2+vY+w\). Then
\[
 u^2-2v=0,\qquad v^2-2uw=a.
\]
The first equation forces \(u=2s,v=2s^2\), so the second forces \(4\mid a\),
a contradiction. The same argument applies to \(-\alpha\), whose conjugate
seed has the same coefficient \(a\). Hence \(\alpha\notin-4K^4\) as well:
otherwise \(-\alpha\) would be a square. Capelli's composition and binomial
criteria now prove irreducibility for every \(d\ge1\). Conversely a reducible
seed plainly gives a reducible composition.

The exact group for an irreducible seed is nevertheless not uniformly a full
wreath product; Theorem 1 of the degree-three classification retains every Kummer relation and every cyclotomic
intersection. For reducible seeds it supplies the full further factorization,
not merely the fact that a factor exists.

Repeated seeds occur precisely when
\(\Delta=-4a^3-27c^2=0\). Since \(c\ne0\), their double root is
\(t=3c/(2a)\in\mathbb Q\), hence is an integer, and
\[
 a=-3t^2,\quad c=-2t^3,\qquad
 f(Y)=(Y-t)^2(Y+2t).
\]
The hypothesis \(4\nmid a\) makes \(t\) odd. Theorem 1 of the degree-three classification uses the
two distinct roots \(t,-2t\), with multiplicities two and one; its orbit
formula therefore handles every repeated member exactly.

For illustration, the allowed seed \(Y^3-3Y-2=(Y-2)(Y+1)^2\) gives
\[
 f(X^d)=(X^d-2)(X^d+1)^2,
 \qquad M=\mathbb Q(\zeta_{2d},2^{1/d}).
\]
Writing \(\varepsilon=2\) if \(4\mid d\), and \(\varepsilon=1\) otherwise,
its group has order \(d\varphi(2d)/\varepsilon\). It consists of the pairs
\(t\in\mathbb Z/d\), \(u\in(\mathbb Z/2d)^\times\), with the single
additional constraint \((-1)^t=\chi_8(u)\) when \(4\mid d\). This follows
because the only proper positive radical of the prime 2 in an abelian
extension of \(\mathbb Q\) is \(\sqrt2\), and \(\sqrt2\in\mathbb Q(\zeta_{2d})\)
exactly when \(8\mid2d\). The squared factor retains multiplicity two.

At \(d=1\), the algorithm reduces exactly to the elementary seed group in
Section 2 of the degree-three classification. The allowed irreducible seed \(Y^3-7Y-7\) has discriminant \(49\)
and group \(C_3\), illustrating why the cyclic alternative is necessary.
The allowed seeds \(Y^3-3Y-4\) and \(Y^3+6Y-2\) have \(S_3\) splitting
fields with quadratic subfields \(\mathbb Q(i)\) and
\(\mathbb Q(\sqrt{-3})\), respectively; these require the fourth- and
sixth-root cases of the general classification for suitable multiples of four or six.


## Further cases and references

The [earlier trace calculation](ternary-necklace-prime-levels.html) gives additional exponent criteria beyond the coefficient range of the theorem. At \(a=-1\) the [explicit character formulas](ternary-necklace-smooth-groups.html) treat both signs and every \(2,3\)-smooth prime-power exponent.

For the two composition criteria see [Rowlinson (1964)](https://doi.org/10.4153/CMB-1964-042-9) and [Guersenzvaig, §3](https://arxiv.org/pdf/1303.5333). The proof of the group formula, including repeated roots, is [Theorem 1 of the general construction](cubic-seed-radical-groups.html).
