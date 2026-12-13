The all-rank seed theorem is already recorded in the Atlas with [Noel’s attribution](https://doi.org/10.5281/zenodo.22857279). This separate exposition supports the [coordinate-power theorem](tutte-uniform-coordinate-powers.html).

## Theorem and exact scope

For every \(1\le r<N\), every characteristic-zero field \(k\), and the uniform matroid \(U_{r,N}\),
\[
\operatorname{Gal}_{k(Y)}T_{U_{r,N}}(X,Y)=S_r.
\]
The geometric group is also \(S_r\), and the splitting field over \(k(Y)\) has constant field exactly \(k\). Thus both the rank and the number of elements are unrestricted. The theorem does not assert the same conclusion after arbitrary specializations of \(Y\), or for arbitrary connected matroids.

The proof also establishes squarefreeness of the discriminant in \(Y\), in addition to determining the group. No finite verification or unresolved square test enters the proof.

## Literature position

The connected-matroid irreducibility theorem is due to Merino–de Mier–Noy. Its characteristic-zero version is also explicit in Goodall–Jouve–Sereni, Corollary 2.7. The latter paper's Theorem 4.5 determines the group for every cycle graph. Its Theorem 4.7(1), printed page 21, determines the uniform-matroid group over \(\mathbb Q(Y)\) when \(N\) is sufficiently large for fixed \(r\); it does not assert the result for every pair \((r,N)\). The all-size arithmetic and geometric conclusion is already recorded in the Atlas from Jacob Noel, Theorem 1.2 of the versioned Zenodo preprint [Full symmetric Tutte monodromy](https://doi.org/10.5281/zenodo.22857279). This chapter is a separate family exposition and supplies the differential identities used in the coordinate-power extension; the seed conclusion is not counted again as a new result.

Primary references:

* C. Merino, A. de Mier, M. Noy, *Irreducibility of the Tutte Polynomial of a Connected Matroid*, J. Combin. Theory Ser. B **83** (2001), 298–304, [author-hosted article](https://web.mat.upc.edu/marc.noy/uploads/2013/05/Tutte-irreducible.pdf), [DOI](https://doi.org/10.1006/jctb.2001.2058).
* A. Goodall, F. Jouve, J.-S. Sereni, *On the irreducibility and monodromy of Tutte polynomials*, [arXiv:2510.05658](https://arxiv.org/abs/2510.05658), [full text](https://arxiv.org/pdf/2510.05658), Corollary 2.7 and Theorems 4.5, 4.7. The [author's publication page](https://iuuk.mff.cuni.cz/~andrew/publications.html), consulted 13 December 2026, lists it as to appear in *Algebraic Combinatorics*.


## 1. Two separated summands and their differential identities

Put \(s=N-r\) and \(B=\binom Nr\), and define
\[
 f(X)=\sum_{i=0}^{r}\binom Ni(X-1)^{r-i},\qquad
 h(Y)=\sum_{i=0}^{s}\binom Ni(Y-1)^{s-i}.
\]
The uniform rank function gives
\[
 T(X,Y):=T_{U_{r,N}}(X,Y)=f(X)+h(Y)-B. \tag{1}
\]
Both summands are monic, with degrees \(r\) and \(s\).

For \(Q(Z)=\sum_{i=0}^{r}\binom NiZ^i\), coefficient comparison gives
\[
 (1+Z)Q'(Z)-NQ(Z)=-sB Z^r.
\]
Taking the reciprocal and translating its variable by one gives
\[
 X(X-1)f'(X)=(rX-N)f(X)+sB, \tag{2}
\]
and, interchanging \(r,s\),
\[
 Y(Y-1)h'(Y)=(sY-N)h(Y)+rB. \tag{3}
\]
The alternating-binomial identity and the defining coefficients give
\[
 f(0)=\binom{N-1}{r},\quad f(1)=B,\quad
 f'(0)=\binom{N-2}{r-1},\quad f'(1)=\binom N{r-1}. \tag{4}
\]
For the derivative at zero, one can also differentiate (2):
\((N-1)f'(0)=r f(0)\). All four quantities are nonzero in characteristic zero. The corresponding statements hold for \(h\).

## 2. Both polynomials are Morse

If \(f'(\alpha)=0\), then \(\alpha\ne0,1\), and (2) gives
\[
 f(\alpha)=\frac{sB}{N-r\alpha}. \tag{5}
\]
The denominator cannot vanish, and the value is nonzero. Differentiating (2) at \(\alpha\) yields
\[
 \alpha(\alpha-1)f''(\alpha)=r f(\alpha)\ne0. \tag{6}
\]
Thus every critical point is simple. Formula (5) is an injective fractional-linear function of \(\alpha\), so the critical values are pairwise distinct. The same proof applies to \(h\). For degree one, the critical-point set is empty.

## 3. The finite branch-value sets are disjoint

Suppose critical points \(\alpha\) of \(f\) and \(\beta\) of \(h\) satisfied
\[
 f(\alpha)+h(\beta)=B. \tag{7}
\]
Equations (5) and its counterpart for \(h\) imply
\[
 \frac{s}{N-r\alpha}+\frac{r}{N-s\beta}=1.
\]
Using \(N=r+s\) and clearing the nonzero denominators gives
\[
 \alpha+\beta-\alpha\beta=0,
 \qquad (\alpha-1)(\beta-1)=1. \tag{8}
\]
On this hyperbola, the defining subset expansion of any rank-\(r\) matroid on \(N\) elements gives
\[
 T\left(X,\frac{X}{X-1}\right)
 =\sum_{A\subseteq E}(X-1)^{r-|A|}
 =\frac{X^N}{(X-1)^s}. \tag{9}
\]
Indeed, the contribution of \(A\) becomes independent of its rank. Since \(\alpha\ne0,1\), equations (8) and (9) contradict \(T(\alpha,\beta)=0\). This proves that the finite branch values of \(f\) and of \(B-h\) are disjoint.

## 4. Squarefree discriminant and transposition inertia

Let \(\alpha_1,\ldots,\alpha_{r-1}\) be the critical points of \(f\). The resultant formula gives
\[
 \operatorname{disc}_X T(X,Y)
 =(-1)^{r(r-1)/2}r^r
   \prod_{i=1}^{r-1}\bigl(f(\alpha_i)+h(Y)-B\bigr). \tag{10}
\]
Every factor has degree \(s\) and is squarefree by Section 3. Two factors cannot share a root, because the critical values of \(f\) are distinct. Consequently the discriminant is squarefree of degree \(s(r-1)\) as a polynomial in \(Y\), up to its nonzero constant factor.

At a discriminant zero \(y_0\), exactly one root \(\alpha_i\) is multiple, and
\[
 T_{XX}(\alpha_i,y_0)\ne0,\qquad T_Y(\alpha_i,y_0)\ne0.
\]
The local equation therefore has ramification index two at this point; all other roots are unramified. Its inertia permutation is a single transposition. At all other finite \(Y\)-values, the cover is unramified. Monicity in \(X\) excludes poles of roots above a finite \(Y\)-value.

## 5. The complete geometric and arithmetic groups

Work over an algebraically closed characteristic-zero field \(\Omega\). The connected-matroid irreducibility theorem makes \(T\) irreducible over \(\Omega(Y)\), so its group \(G\le S_r\) is transitive.

The finite inertia groups generate \(G\). In fact, let \(H\) be the normal subgroup they generate. The fixed field of \(H\) gives a cover of the projective line ramified at most above infinity. If this cover had degree \(d>1\), the characteristic-zero Riemann–Hurwitz formula would give
\[
 2g-2=-2d+\sum_{P\mid\infty}(e_P-1)
       \le -2d+(d-1)=-d-1<-2,
\]
which is impossible. Hence \(H=G\). By Section 4, \(G\) is generated by transpositions. A transitive permutation group generated by transpositions is the full symmetric group: the graph with these transpositions as edges is connected, and the edge transpositions of a connected graph generate its full symmetric group. Therefore \(G=S_r\).

For any characteristic-zero field \(k\), its geometric group over \(\overline{k}(Y)\) is thus \(S_r\). It is contained in the arithmetic group over \(k(Y)\), which is itself a subgroup of \(S_r\); equality follows. The constant-field quotient is trivial. The case \(r=1\) has the trivial group \(S_1\), as asserted.

### An independent way to obtain geometric irreducibility

The argument does not essentially require the connected-matroid irreducibility theorem. Since \(f\) is Morse, the same finite-inertia argument gives \(S_r\) for \(f(X)-t\) over \(\Omega(t)\). Take the Galois closure of \(t=B-h(Y)\) as well. Their splitting fields have disjoint finite branch sets by Section 3. Their intersection is Galois and ramified at most over infinity, so Riemann–Hurwitz makes it \(\Omega(t)\). The splitting field of \(f(X)-t\) is consequently linearly disjoint from \(\Omega(Y)\), and its base change has the unchanged group \(S_r\). This also proves irreducibility of (1).

## Catalogue consequence

The whole uniform-matroid subfamily is determined in every rank and size, including cycle graphs \(U_{N-1,N}\). Duality exchanges the two variables and gives \(S_{N-r}\) when the polynomial is regarded as a polynomial in \(Y\) over \(k(X)\). The unrestricted connected-matroid record retains its separate unresolved scope.
