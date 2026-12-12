# Monomial symmetric polynomials for all partitions in rank at least three

<span id="monomial-symmetric-all-shapes-theorem"></span>

For a partition \(\lambda=(\lambda_1,\ldots,\lambda_r)\), let \(m_\lambda\) be the sum of the distinct monomials obtained by permuting the exponents. Write \(b=\lambda_r\) and \(\mu=\lambda-(b^r)\). Then

\[m_\lambda=(x_1\cdots x_r)^b m_\mu.\]

**Theorem.** In characteristic zero, for every \(r\ge3\) the residual \(m_\mu\) is \(1\) if \(\mu=0\), and is absolutely irreducible otherwise. Repetitions among the parts of \(\mu\) are allowed. For each nonzero \(\mu\) this remains true in the Laurent ring after any dominant monomial substitution, including nonzero scalar multipliers.

The [strict case](monomial-symmetric-strict-shapes.html#ffi-lem-strict-monomial) uses hexagonal Newton faces. With repeated exponents the relevant faces may meet in just a vertex. The exceptional configuration below is settled by comparing Laurent coefficients.

## Induction on the number of variables {#monomial-symmetric-faces}

It suffices to work over \(\mathbb C\) since the coefficients are rational and absolute irreducibility is unchanged under extension of algebraically closed fields. Work in the Laurent ring, whose units are scalar monomials. Every coordinate is absent from some term because \(\mu_r=0\). Thus Laurent irreducibility gives ordinary irreducibility. Start with the [rank-three lemma](monomial-symmetric-rank-three.html) and suppose \(r\ge4\).

We use the following facts about a product \(F=GH\). Write \(\mathcal N(F)\) for the convex hull of its exponent vectors. For any linear functional, the terms of maximal weight in the product are the product of the two maximal-weight forms, since that product is nonzero. Hence \(\mathcal N(F)=\mathcal N(G)+\mathcal N(H)\). Each vertex \(v\) has a unique decomposition \(v=g_v+h_v\) into vertices of the summands. Indeed, a functional exposing just \(v\) must expose a point in each summand. Every vertex of either summand occurs in such a decomposition, by perturbing a functional exposing it to have unique maxima in both summands.

On a face whose Laurent polynomial is irreducible, one factor face is a single point. Thus either \(g_v\) is constant along that face or \(h_v\) is. Two such faces meeting along at least two vertices force the same choice, since otherwise both summands would be constant on their intersection. This is the irreducible case of the face argument of [Faust and Lopez Garcia, Lemma 2.3 and Theorem 2.4](https://arxiv.org/pdf/2302.11534#page=12).

Put \(a=\mu_1>0\). First suppose \(\mu_2>\mu_{r-1}\). For \(F=m_\mu\), denote by \(U_i\) the face with exponent \(a\) in coordinate \(i\), and by \(L_j\) the face with exponent \(0\) in coordinate \(j\). The face polynomials are, up to Laurent units, monomial symmetric polynomials in \(r-1\) variables obtained by deleting one largest or smallest exponent. Both shorter shapes are nonconstant, so all these face polynomials are irreducible by induction. Adjoining an unused Laurent variable preserves primality.

For \(i\ne j\), the remaining coordinates on \(U_i\cap L_j\) run through the permutations of \((\mu_2,\ldots,\mu_{r-1})\). They give at least two distinct vertices. Every distinct permutation is a vertex, as one sees by maximizing a weight with coordinates ordered strictly to match the exponents. The bipartite graph with these incidences \(U_i,L_j\) for \(i\ne j\) is connected. The same summand is therefore constant on every one of these faces, with the same value on all of them. They contain every vertex, so that summand is a point and the corresponding factor is a unit.

## Equal middle parts {#monomial-symmetric-middle}

It remains to treat \(\mu=(a,b^{r-2},0)\), where \(b\) now denotes the common middle part. For \(b=0\) or \(b=a\), inversion if necessary gives a Laurent unit times a Fermat form. A sum of \(s\ge3\) pure powers of the same positive degree \(d\) is irreducible. Regard it as monic in one variable and use Eisenstein at a prime divisor of the sum of the other \(s-1\) powers. That sum is squarefree since it is coprime to its partial derivative in any one of its variables.

Assume \(0<b<a\) and put \(p=a-b,\ q=b\). Divide by \((x_1\cdots x_r)^b\) in the Laurent ring. Inversion of all variables exchanges \(p,q\), so take \(p\ge q\). We must show that

\[F=\sum_{i\ne j}x_i^p x_j^{-q}=AB-C,\]

\[A=\sum_i x_i^p,\quad B=\sum_i x_i^{-q},\quad C=\sum_i x_i^{p-q}\]

is irreducible. Its vertices are \(v_{ij}=p e_i-q e_j\) for \(i\ne j\), with \(e_i\) the standard coordinate vectors. The faces \(U_i\) with fixed first index and \(L_j\) with fixed second index are now Fermat forms in \(r-1\ge3\) variables up to inversion and a unit, hence irreducible.

Write \(v_{ij}=g_{ij}+h_{ij}\) for a factorization \(F=GH\). For fixed \(i\), each difference \(g_{ij}-g_{ij'}\) is either always zero or always \(-q(e_j-e_{j'})\) according to which factor is constant on \(U_i\). For fixed \(j\), the alternatives on \(L_j\) are zero and \(p(e_i-e_{i'})\). Choose four distinct indices \(i,i',j,j'\). The vector

\[g_{ij}-g_{ij'}-g_{i'j}+g_{i'j'}\]

is parallel to both \(e_j-e_{j'}\) and \(e_i-e_{i'}\), hence zero. For any \(i,i'\) there are two available other indices. Consequently all the \(U_i\) make the same choice, and likewise all the \(L_j\). If the choices agree, connectivity again makes one factor a unit.

Otherwise exchange the factors so that \(g_{ij}\) depends only on \(i\) and \(h_{ij}\) only on \(j\). The identity \(g_i-p e_i=-h_j-q e_j\) for \(i\ne j\) makes this a common integral vector by connectivity. Multiplying the factors by inverse Laurent monomials, we may take \(g_i=p e_i\) and \(h_j=-q e_j\). These are all the summand vertices. The products of the corresponding vertex coefficients equal \(1\) whenever \(i\ne j\), so a reciprocal scalar rescaling makes every vertex coefficient \(1\).

## Excluding the two simplex factors {#monomial-symmetric-coefficients}

Now \(\mathcal N(G)\) is the simplex with vertices \(p e_i\), and \(\mathcal N(H)\) the simplex with vertices \(-q e_j\). Comparing the coefficient of \(x_j^{-q}\) in \(GH\) gives

\[G\big|_{x_j=0}=\sum_{i\ne j}x_i^p.\]

Indeed, only the vertex term \(x_j^{-q}\) of \(H\) reaches this exponent. The dual comparison at exponent \(p\) in \(x_i\) gives the analogous identity for \(H\) as a polynomial in the inverse variables. Thus \(G=A+G'\), \(H=B+H'\), where every term of \(G'\) has all exponents strictly positive and every term of \(H'\) has all exponents strictly negative.

Subtraction gives \(GH'+BG'=-C\). If \(H'\ne0\), let \(-\ell<0\) be its lowest exponent of \(x_1\). The coefficient of \(x_1^{-\ell}\) in \(GH'\) is

\[\left(\sum_{i\ne1}x_i^p\right)[x_1^{-\ell}]H'.\]

It has strictly negative lowest exponent in \(x_2\), since the first factor has lowest \(x_2\)-exponent zero and orders add. Yet the coefficient at \(x_1^{-\ell}\) in \(BG'\) is an ordinary polynomial in the remaining variables, coming only from \(x_1^{-q}G'\). The right side has no negative powers of \(x_1\). This is impossible.

Hence \(H'=0\) and \(B\) divides \(C\). If \(p=q\), then \(C=r\) is a unit. Otherwise \(C\) and \(B\) are irreducible by the Fermat argument and inversion. They cannot be associates. Their Newton simplices would be translates, forcing \(p-q=q\) by the coordinate widths. Each coordinate has its minimum at a unique vertex for the negative simplex and at \(r-1\) vertices for the positive simplex. This final contradiction completes the induction.

## Dominant substitutions {#monomial-symmetric-substitutions}

For every \(N\ge1\) we have \(m_\mu(x_1^N,\ldots,x_r^N)=m_{N\mu}(x)\). The just-proved theorem applies to \(N\mu\). The [lattice lemma](symmetric-monomial-substitution.html#ffi-lem-monomial-pullback) therefore gives irreducibility over algebraically closed constants after \(x_i=c_i\prod_j z_j^{a_{ij}}\) for any integer exponent matrix of row rank \(r\) and \(c_i\ne0\). Laurent units must still be removed when clearing denominators. For polynomial coordinate powers see the [factorizations and root actions](monomial-symmetric-coordinate-powers.html).
