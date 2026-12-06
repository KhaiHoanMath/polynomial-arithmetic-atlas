# Weight enumerators of Hamming and Golay codes

For a linear code $C$ over $\mathbb F_q$, we study $W_C(X)=\sum_{c\in C}X^{\mathrm{wt}(c)}$ as a polynomial **over $\mathbb Q$**. Its splitting group concerns the roots of this univariate polynomial. Throughout, a word with no nonzero entries has weight zero.


## Simplex and Hamming codes {#proof-codes--simplex-and-hamming-codes}


Let $q=p^a$ be a prime power, $m\ge2$, $n=(q^m-1)/(q-1)$, $w=q^{m-1}$ and $A=q^m-1$. The simplex code has enumerator $1+AX^w$, since each nonzero linear form is nonzero at $w$ points of the projective space indexing its columns. The dual Hamming enumerator is
\[
q^{-m}(1+(q-1)X)^{n-w}
\bigl[(1+(q-1)X)^w+A(1-X)^w\bigr].
\]
This is the MacWilliams identity. The rational substitution $Y=(1+(q-1)X)/(1-X)$ identifies the bracketed residual with $Y^w+A$ on the projective line. [Y. Bazlov, *Coding theory*, §8, Theorem 8.3 and the Hamming enumerator following the MacWilliams identity](https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf)

Except at $(q,m)=(3,2)$, $A$ has a prime divisor $l$ with $p\nmid v_l(A)$. For $p=2$, $A\equiv3\bmod4$, so $A$ is not a square. For odd $p$, if $A=b^p$ then $p\mid b+1$ and $b\ge p-1$. Since $b^p+1$ is a power of $p$, the integer $(b^p+1)/(b+1)$ must be $p$: its $p$-adic valuation is one by the binomial expansion at $b=-1$. The increasing quotient equals $3$ when $(p,b)=(3,2)$ and is larger than $p$ in all other cases with $b\ge p-1$. For example for $p\ge5$ its leading two terms already give $b^{p-2}(b-1)>p$. Thus the exceptional case has $q^m=9$, as claimed.

The prime $l$ differs from $p$ and is unramified in $\mathbb Q(\zeta_w)$. If $\alpha^w=-A$, then the valuation $v_l(\alpha)=v_l(A)/w$ has denominator $w$, forcing degree at least $w$ over the local cyclotomic base. Thus $Y^w+A$ is irreducible even over $\mathbb Q(\zeta_w)$. Its splitting group over $\mathbb Q$ is the full affine group $C_w\rtimes(\mathbb Z/w\mathbb Z)^\times$: translations and multipliers give the usual upper bound, and the splitting field has degree $w\varphi(w)$. The same holds for the reciprocal simplex polynomial and for the Hamming residual. No root is lost at infinity, since an irreducible binomial of degree $w\ge2$ has no rational root. The forced root $-1/(q-1)$ has multiplicity exactly $n-w$.

At $(q,m)=(3,2)$ the binomial is $Y^3+8$. Both code enumerators are $1+8X^3=(1+2X)(1-2X+4X^2)$ and the group is $C_2$. The value $Y=-2$ is the image of $X=\infty$ in the Hamming substitution, explaining why the residual has degree two.


## The extended Golay codes and the hexacode {#proof-codes--the-extended-golay-codes-and-the-hexacode}


The following table lists the enumerator with one variable and its exact rational splitting group. All three are irreducible.

| Code | $W_C(X)$ | Group |
|:--|:--|:--|
| Extended binary Golay, length $24$ | $1+759X^8+2576X^{12}+759X^{16}+X^{24}$ | $S_4\times C_2$ |
| Extended ternary Golay, length $12$ | $1+264X^6+440X^9+24X^{12}$ | $S_4$ |
| Quaternary hexacode, length $6$ | $1+45X^4+18X^6$ | $S_3$ |

The enumerators are classical. [K. Chinen, *Discrete Math.*, equations (7.5)–(7.6)](https://doi.org/10.1016/j.disc.2007.12.022) · [A. E. Brouwer, *The Witt designs, Golay codes and Mathieu groups*, weight distributions](https://aeb.win.tue.nl/2WF02/Witt.pdf) · [Kyushu University, Math-for-Industry Lecture Note Series 73, hexacode weight enumerator, PDF p. 101](https://www.imi.kyushu-u.ac.jp/wp-content/uploads/2022/07/mil_73.pdf)

For the three rows take respectively $(q,h)=(2,4),(3,3),(4,2)$. The transformations $R:X\mapsto\zeta_hX$ and $S:X\mapsto(1-X)/(1+(q-1)X)$ preserve the zero set by the displayed exponents and the self-dual MacWilliams identity (Hermitian duality gives the same weight enumerator for the hexacode). Over $K=\mathbb Q(\zeta_h)$ they generate a group $D$ of order $24,12,6$, respectively. In the binary case they permute the six vertices $0,\infty,\pm1,\pm i$ of an octahedron: both are rotations on the Riemann sphere, they act transitively, and the stabilizer of $0$ contains the quarter-turn. The full rotation group is $S_4$ of order $24$. In the ternary case they act faithfully on $\{0,1,\zeta_3,\zeta_3^2\}$ as a three-cycle and a double transposition generating $A_4$. In the hexacode case they induce two different transpositions on $\{\infty,1/3,-1/3\}$.

The following good primes split in $K$. The parenthetical notation gives all factor degrees, with exponents indicating repetition of a degree.

| Code | First factorization | Second factorization |
|:--|:--|:--|
| Binary | $p=5:\ (3^8)$ | $p=29:\ (4^6)$ |
| Ternary | $p=7:\ (3^4)$ | $p=61:\ (2^6)$ |
| Hexacode | $p=11:\ (3^2)$ | $p=5:\ (2^3)$ |

The all-cubic reduction rules out a root of degree at most two over $K$. Every nonidentity Möbius transformation has fixed points of degree at most two there. Thus $D$ acts freely on the roots and, by the group orders, regularly. The Galois group over $K$ centralizes this regular action, so embeds in the opposite regular group $D$. In the binary case the two Frobenius orders $3$ and $4$ force $S_4$, since its only subgroup of index two is $A_4$. In the ternary case the orders $3,2$ force $A_4$, which has no subgroup of order six. In the last case they force $S_3$. In particular every polynomial remains irreducible over $K$.

In the first two cases $K$ is contained in the splitting field, since the quotient of a nonzero root and its rotation gives $\zeta_h$ or its inverse. For the binary row the rational group has index-two normal subgroup $S_4$ with trivial center and only inner automorphisms. Correcting any lift of the nontrivial coset by an element of $S_4$ gives a commuting involution, hence $S_4\times C_2$. For the ternary row conjugation inverts $R$ in the left regular $A_4$. A three-cycle and its inverse are in different conjugacy classes in $A_4$. Thus its action is outer, also on the right regular copy: after choosing a base point, a permutation normalizing a regular group acts on its left and right copies by the same outer class. The rational group therefore embeds in $\operatorname{Aut}(A_4)=S_4$ and has its full order.


## The punctured binary and ternary Golay codes {#proof-codes--the-punctured-binary-and-ternary-golay-codes}


The binary length-$23$ enumerator has $(1+X)^7$ times one irreducible factor of degree $16$. The ternary length-$11$ enumerator has $(1+2X)^2$ times one irreducible factor of degree $9$. Their groups have orders $12288$ and $162$, respectively.

Indeed, the dual shortened codes have enumerators $1+506Y^8+1288Y^{12}+253Y^{16}$ and $1+132Y^6+110Y^9$. Shortening the corresponding extended code retains a fraction $(n-j)/n$ of its words of weight $j$, by coordinate transitivity. Applying the MacWilliams transform and removing its forced linear factor now reduces the root problems by a rational Möbius change to
\[
f_B(Z^4),\quad f_B(T)=T^4+506T^2+1288T+253,
\qquad
f_T(Z^3),\quad f_T(T)=T^3+132T+110.
\]
Here $Z=(1+(q-1)X)/(1-X)$. In each case the residual has its stated full degree, since the leading coefficient in $X$ is nonzero. [A. E. Brouwer, *The Witt designs, Golay codes and Mathieu groups*, §1, code enumerators](https://aeb.win.tue.nl/2WF02/Witt.pdf)

Over $\mathbb Q(i)$ the quartic has group $S_4$, since the split primes $5$ and $13$ give patterns $(4)$ and $(1,3)$. Its unique quadratic subfield over $\mathbb Q$ is $\mathbb Q(\sqrt{-23})$ by its discriminant $-2^{30}7^2 23^3$. The cubic is irreducible modulo $7$ and has discriminant $-2^2 3^9 11^2$, of square class $-3$. Its rational group is $S_3$ and its splitting field contains $\zeta_3$.

For the quartic work in its splitting field with $i$ adjoined and use the prime $11$. For the cubic work in its splitting field and use the prime $5$. These primes are unramified, the indicated polynomials are squarefree there, and the constant has valuation exactly one. At a place above the chosen prime precisely one root has valuation one, while all others have valuation zero. Transitivity gives such a place distinguishing each root. Thus the four quartic roots are independent modulo fourth powers, and the three cubic roots independent modulo cubes, by taking valuations of any proposed multiplicative relation. Kummer theory gives the full translation kernels $C_4^4$ and $C_3^3$.

In the binary case the group is $C_4^4\rtimes(S_4\times C_2)$, where the $S_4$ permutes the four coordinates and the last involution inverts all four. In the ternary case it is $C_3^3\rtimes S_3$: even permutations permute coordinates and odd ones also invert all of them, because the sign cuts out $\mathbb Q(\zeta_3)$. These semidirect products follow without a choice of compatible lifts. Label one radical in each block. An automorphism acts through translations of the labels, a permutation of blocks, and its cyclotomic action. The upper permutation bound obtained this way has exactly the degree already proved for the splitting field. Both groups are transitive on the residual roots.


## First-order binary Reed–Muller and extended Hamming weight enumerators {#proof-codes--first-order-binary-reed-muller-and-extended-hamming-weight-enumerators}


Write $w=2^{m-1}$ for $m\ge2$. The first-order binary Reed–Muller code evaluates affine functions on $\mathbb F_2^m$. The two constant functions have weights $0,2w$. For each of the $2^m-1$ nonzero linear parts, both choices of the constant give weight $w$. Thus its univariate weight enumerator is
$$W_m(X)=X^{2w}+(4w-2)X^w+1.$$
It is irreducible over $\mathbb Q$ precisely when $m\notin\{3,7\}$. In either exceptional case it has exactly two irreducible factors of degree $w$. The splitting groups below also apply to the dual extended Hamming enumerators. [*Reed–Muller Codes and Boolean Functions*, Chapter 10](https://www.paris.inria.fr/secret/Anne.Canteaut/MPRI/rm.pdf) · [Extended Hamming code and its dual, Error Correction Zoo](https://errorcorrectionzoo.org/c/extended_hamming).

**The irreducibility test.** Put $K=\mathbb Q(\sqrt{w(w-1)})$, $\beta=\sqrt w+\sqrt{w-1}$ using positive square roots, and $z=-\beta^2$. The two roots after setting $Y=X^w$ are $z,z^{-1}$. Neither is rational, since $w(w-1)$ lies strictly between consecutive squares. For any $r$ with $r^w=z$, $K\subset\mathbb Q(r)$, so $W_m$ is irreducible precisely when $X^w-z$ is irreducible over $K$. The Vahlen–Capelli binomial criterion reduces this to $z\notin K^2$ and, if $4\mid w$, $z\notin-4K^4$. The first condition holds since $z<0$ in a real embedding. The second fails precisely when $\beta/2$ is a square in $K$. [A. Schinzel, *Solved and unsolved problems on polynomials*, p. 149, Capelli’s theorem](https://bibliotekanauki.pl/articles/1359644.pdf#page=1).

For even $m\ge4$ one has $w=2a^2$ and $w-1\equiv7\pmod8$. Then $\sqrt2\notin K$, hence $\beta\notin K$ because $\beta+\beta^{-1}=2\sqrt w$. At $m=2$ there is no fourth-power condition. For odd $m$ put $s=\sqrt w=2^{(m-1)/2}$. The positive square root of $\beta/2$ is $(\sqrt{s+1}+\sqrt{s-1})/2$. This belongs to $K$ exactly when $s+1$ or $s-1$ is square. Indeed its reciprocal gives the difference of the same radicals, so both radicals must belong to $K$. The odd coprime integers $s-1,s+1$ have product in the defining square class of $K$. If neither is square, their distinct quadratic fields cannot both be $K$. The converse follows directly. Now $2^k-1$ is a square only at $k=1$, by reduction modulo four for $k\ge2$. If $2^k+1=t^2$, then $t-1,t+1$ are positive powers of two differing by two, forcing $k=3$. These are precisely $m=3,7$.

**The splitting field and its root action.** Write $D=K(\zeta_w)$, with compatible roots of unity $\zeta_j=e^{2\pi i/j}$. The Galois group of $D/\mathbb Q$ is $C_2\times(\mathbb Z/w)^\times$. The unique real quadratic subfield of a $2$-power cyclotomic field of conductor at least eight is $\mathbb Q(\sqrt2)$. For odd $m$ the defining positive square class of $K$ is odd, and for even $m\ge4$ the preceding nonsquare $w-1$ excludes equality. The conductors two and four give the same disjointness directly.

Choose $e,V$ from the following table and take $r^e=V$. Then $r^w=z$, and the splitting field is $D(r)$, with $[D(r):D]=e$.

| Index | $e$ | $V$ | Order over $\mathbb Q$ |
|---|---:|---|---:|
| $m=2$ | $2$ | $z$ | $4$ |
| $m=3$ | $1$ | $(1+i)(1+\sqrt3)/2$ | $4$ |
| $m=7$ | $w/4$ | $(1+i)(3+\sqrt7)/2$ | $1024$ |
| All other $m\ge4$ | $w/2$ | $i\beta$ | $w\varphi(w)$ |

For the last line, $D$ contains $\beta$ and $\zeta_8$ so $i$ is a square there. If $m$ is even, an automorphism of $\mathbb Q(\sqrt w,\sqrt{w-1})$ changes both radicals' signs. Thus $\beta$ has a negative conjugate. A positive real element with a negative conjugate has no square root in the abelian field $D$: a real square root in an abelian Galois extension has only real conjugates. If $m$ is odd and $m\ge5$, $\sqrt\beta=(\sqrt{2(s+1)}+\sqrt{2(s-1)})/2$. The odd positive square classes of quadratic radicals in $D$ are $1$ and the square class of $(s-1)(s+1)$. Indeed the quadratic characters of $D$ are generated by those of $-1,2,(s-1)(s+1)$. As $\sqrt2\in D$, the same coprimality argument shows that $\beta$ is a square only at $m=7$. In that case $\beta=8+3\sqrt7$ has square root $\delta=(3+\sqrt7)/\sqrt2$. It has a negative conjugate and cannot itself be a square in $D$. Here $V=\zeta_8\delta$, where $\zeta_8$ is a square because $16\mid w$. These observations prove $V$ nonsquare whenever $e>1$, including $m=2$ by reality. When $4\mid e$, $i\in D$ ensures $-4D^4\subset D^2$. Thus $X^e-V$ is irreducible by the same binomial criterion. The entries with $m=2,3$ and the identities $V^{w/e}=z$ also follow by direct squaring.

All roots are $r^\sigma\zeta_w^k$ for $\sigma=\pm1$, $k\bmod w$. They generate $K$ by raising to the $w$th power, and generate $\zeta_w$ by taking ratios in a block. The following permutations specify the exact group, including its action in the reducible cases. For each $h\in\operatorname{Gal}(D/\mathbb Q)$, write $h(z)=z^\epsilon$, $h(\zeta_w)=\zeta_w^b$. For every $j\bmod w$ satisfying $\zeta_w^{ej}V^\epsilon=h(V)$, include
$$ (\sigma,k)\longmapsto(\epsilon\sigma,bk+\sigma j). $$
Indeed such a $j$ is exactly a possible lift $r\mapsto\zeta_w^j r^\epsilon$ of $h$, by the minimal polynomial $X^e-V$. There are $e$ choices over each $h$. For $m=2,3$ the abstract group is $C_2^2$.

The exceptional factors are explicit. For $m=3$ they are $(X^2+1)^2\pm2X(X^2-1)$. For $m=7$ set $T=X^{16}$. The factors are $T^4+18T^2+1\pm6T(T^2+1)$. Expansion verifies both products. When $m=3$, each root generates $K(i)$ and has degree four. At $m=7$ each possible $r^{16}$ is $i^jV$ or $i^jV^{-1}$. Its fourth power recovers $K$, and it then recovers $i$ by the displayed expression for $V$. Consequently its field is $K(i)$ and adjoining a sixteenth root has degree sixteen already over $D$, hence also over $K(i)$. This gives degree 64 for each root. Each irreducible factor has the full splitting field as well: the ratio of two conjugate values of $r^{16}$ under complex conjugation is $i$ or $-i$, and a ratio of their sixteenth roots is therefore a primitive 64th root of unity. For $m=3$ equality follows from the quartic root field directly.

Finally, the dual binary extended Hamming code has weight enumerator
$$ E_m(X)=2^{-m-1}(1+X)^{2w}W_m\!\left(\frac{1-X}{1+X}\right) $$
by the MacWilliams identity. Both enumerators have full degree $2w$ and neither has a root at $-1$. This rational fractional linear involution gives a Galois-equivariant bijection of their roots, preserving individual factor degrees, splitting fields and group actions. [F. J. MacWilliams, *A theorem on the distribution of weights in a systematic code*, Bell System Tech. J. **42** (1963), 79–94](https://doi.org/10.1002/j.1538-7305.1963.tb04003.x).


## Duursma zeta polynomials {#proof-codes--duursma-zeta-polynomials}


Let $C$ be a linear $[n,k,d]_q$ code with homogeneous Hamming weight enumerator $W_C(x,y)=\sum_w A_w x^{n-w}y^w$. Duursma's zeta polynomial $P_C$ is the unique polynomial of degree at most $n-d$ satisfying
$$
[T^{n-d}]\frac{P_C(T)}{(1-T)(1-qT)}\bigl(y+(x-y)T\bigr)^n
=\frac{W_C(x,y)-x^n}{q-1}.
$$
For the binary Golay expression below, put $h(U)=13U^5+78U^4+130U^3-118U-36$. All splitting fields and irreducibility statements in the table are over $\mathbb Q$. [Duursma, §9, Definition 9.3 and Example 9.7](https://doi.org/10.1090/S0002-9947-99-02179-0) and [Chinen–Imamura, Definition 1.1, equation (1.1), p. 55](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/04-chinen-imamura.pdf).

| Code | $P_C(T)$ | Factorization and group |
|---|---|---|
| Binary extended Golay $[24,12,8]_2$ | $T^5h(2T+T^{-1})/12597$ | Irreducible of degree ten, $C_2^5\rtimes S_5$ of order 3,840 |
| Ternary extended Golay $[12,6,6]_3$ | $(3T^2+3T+1)/7$ | Irreducible quadratic, $C_2$ with splitting field $\mathbb Q(\sqrt{-3})$ |
| Binary extended Hamming $[8,4,4]_2$ | $(2T^2+2T+1)/5$ | Irreducible quadratic, $C_2$ with splitting field $\mathbb Q(i)$ |
| Hexacode $[6,3,4]_4$ | $1$ | Unit with trivial group |

**Computing the polynomials.** Write $Z=P_C/((1-T)(1-qT))$. Substituting $x=y+z$ in the defining identity and comparing the coefficient of $z^r y^{n-r}$ yields
$$
[T^{n-d-r}] Z(T)=\frac{\sum_{d\le w\le n-r}A_w\binom{n-w}{r}}{(q-1)\binom nr},\qquad 0\le r\le n-d.
$$
Multiplication by $(1-T)(1-qT)$ now gives every coefficient. The nonzero-weight counts in increasing weight order are $759,2576,759,1$ at weights $8,12,16,24$ for binary Golay, and $264,440,24$ at weights $6,9,12$ for ternary Golay. Duursma also records both quadratics in Example 9.7. The hexacode is MDS, so its zeta polynomial has degree zero and $P_C(1)=1$. [Chinen, §7, equations (7.5)–(7.6) in the journal edition](https://doi.org/10.1016/j.disc.2007.12.022), [Duursma, Proposition 9.2 and Example 9.7](https://doi.org/10.1090/S0002-9947-99-02179-0), and [hexacode parameters and MDS property](https://errorcorrectionzoo.org/c/hexacode).

**The degree-ten group.** The five roots of $h$ index the pairs $\{T,1/(2T)\}$, so the group embeds in the signed permutation group $C_2^5\rtimes S_5$. At 5 the factor degrees of $h$ are $(2,3)$ and those of the degree-ten numerator are $(3,3,4)$. At 7 the corresponding degrees are $(5)$ and $(10)$. Both reductions are squarefree and preserve degree. Thus the action on pairs is transitive and contains a transposition, the cube of the first Frobenius. A transitive group of prime degree is primitive, and the transpositions conjugate to this one generate $S_5$: the graph of their edges has an invariant partition into connected components and must be connected. The sixth power of Frobenius at 5 fixes the pairs and flips exactly two, while the fifth power at 7 flips all five. Conjugating the two flips by the full action on pairs generates every even set of flips. The latter odd flip vector supplies the whole kernel. This proves the displayed group; the ten-cycle also proves irreducibility. The accompanying script verifies each factor-degree list using $\gcd(f,X^{p^j}-X)$.

**Puncturing and shortening.** The same answers hold for the ordinary binary and ternary Golay codes, the binary Hamming $[7,4,3]_2$ code, and their duals. Each table entry is unchanged by one puncture or one shortening. Indeed, coordinate transitivity gives the punctured enumerator $(\partial_x+\partial_y)W_C/n$ and the shortened enumerator $\partial_x W_C/n$, by counting the words whose deleted coordinate is nonzero or zero. Since $1<d<n$, some minimum-weight word contains the chosen coordinate and another omits it. The new minimum distances are therefore $d-1$ and $d$. Applying the two differential operators to the defining identity multiplies its kernel by $1$ and $T$, respectively, after lowering its exponent to $n-1$. Uniqueness gives the same $P_C$ in both cases. This reasoning applies to every one of the four transitive codes in the table. [Duursma, discussion following Example 9.7](https://doi.org/10.1090/S0002-9947-99-02179-0).
