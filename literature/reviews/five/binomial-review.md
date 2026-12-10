# Binomial truncations and geometric-sum derivatives

This mathematical review covers Sections 2–8 of the 10 December 2026 manuscript. The result concerns integers $1\le d\le15$, $n\ge d+2$ and $P_{n,d}(X)=\sum_{i=0}^d\binom niX^i$ over $\mathbb Q$. I found no unresolved gap in the reductions I checked. The proofs are unrefereed and computer-assisted. This review records the logical checks and two independent computations. The certified Thue calls and quaternionic enumeration are separate proof inputs.

In the order $(d,n)$ the four exceptions to $S_d$ are $(4,7)$ with the dihedral group of order eight, $(6,8)$ and $(6,10)$ with $\mathrm{PGL}_2(5)$ in degree six, and $(12,16)$ with $A_{12}$. Every group in this list is transitive. The unrestricted variable-degree question remains outside this result.

## Sextic reduction and arithmetic of the curve

[Dubickas and Šiurys](https://doi.org/10.1007/s12044-016-0325-0) established irreducibility through degree six. [Filaseta and Moy](https://doi.org/10.4064/cm7474-3-2018) conjectured the symmetric sextic group for every $n\ge11$. The prior finiteness result appears in [Juillerat’s dissertation](https://scholarcommons.sc.edu/etd/6321/). [Klahn and Technau](https://arxiv.org/pdf/2304.12658), Theorem 2 and the discussion following it, credit Juillerat and Rouse and give a proof using a curve of genus seven.

Here the five-cycle forces the even subgroup to be doubly transitive. Its possible orders are 30, 60 and 360. In the first case six Sylow five groups use 24 nonidentity elements, leaving room for only one Sylow three group. This would contradict primitivity. A transitive subgroup of order 120 in $S_6$ stabilizes a pentad under the outer action. Hence any exceptional group produces a rational resolvent root, even on a fiber with repeated resolvent roots. Simplicity is needed only for the reverse implication at the displayed exceptional indices.

Squared root differences are invariant under reflection. The degree bound of 18 in $m=(n-3)^2$ permits the 19 distinct evaluations for $7\le n\le25$. The modulus at each evaluation exceeds twice the bound on the absolute values of the integral coefficients on both sides. The two excluded substitution values $u=0,1$ yield $m=16,32/17$ respectively. Neither affects the integer range $m\ge25$.

For the quintic field, the Minkowski bound is below 32. The listed principal prime ideals suffice, and the three independent unit classes have the full dimension from the signature $(1,2)$. At a prime away from 2 and 5, a coincidence of an integral rational abscissa with a root of the defining polynomial can occur at only one prime of residue degree one because the discriminant is a unit there. This explains where the square norm forces even valuation. For the dyadic covering, omitting a local condition when the chosen center is too close to the root can only enlarge the retained set.

For each two-isogeny pair the product of the local image sizes is $4|\mathcal O_F/2\mathcal O_F|$, by comparison with multiplication by two on an open formal subgroup. Reaching that product with the local witnesses proves both image lists complete. Over the number field the corresponding product is $2^{2+r}$ for rank $r$. This gives upper bounds $2,2,3,2,3$. The matching first-digit ranks force equality. More precisely, the kernel of reduction in the global group is torsion-free and its first digit is injective modulo 47 by dimension. Divisibility by 47 inside that subgroup therefore follows from vanishing of the first digit. Iteration controls every higher digit. No assertion that the chosen points form a Mordell–Weil basis is required.

### Independent check at 47

The standard-library script `check_sextic_digits.py` uses projective coordinates with $x=X/Z^2$, $y=Y/Z^3$ over the quintic ring modulo $47^2$. It obtains the local parameter $-XZ/Y$ by doubling and mixed addition. It checks the curve equation along the scalar multiplication and checks the unit needed at each division. In each row a point killed on reduction by $N=229348004$ survives multiplication by 4. The prime $N/4=57337001$ exceeds the length of the Hasse interval, so the group order is exactly $N$.

| Class | First-digit dimension | Admissible residues of the abscissa modulo 47 |
| --- | ---: | --- |
| 0 | 2 | 1, 46 |
| 5 | 2 | 2, 35 |
| 7 | 3 | 0, 4, 29 |
| 101 | 2 | 45 |
| 103 | 3 | 5, 20 |

The direction at infinity increases the rank in every row. The tangent direction at each surviving disk also increases the rank. Two distinct rational abscissas in the same disk would give a nonzero higher digit in that tangent direction, which is impossible. Substitution of both signs at the ten abscissas gives eleven finite nonzero values of $m$ after exclusions. Their only rational squares are $4,9,25,49$, and only $25,49$ meet $m\ge25$. This check assumes the global point and descent inputs.

## Degrees seven through fifteen

The shifted coefficient formula gives the exact valuations when $p^e>d$ and $e=v_p(n-j)$. For $p>d$ all interior points above a nonhorizontal side are strictly above its supporting line. Scaling and lifting the simple roots of the binomial on that side bounds its inertia order by the side length even when the slope is reducible. This is needed to isolate the three-cycles. At small primes the denominator arguments by themselves imply divisibility of the group order. In degree twelve an order-five element can have two disjoint five-cycles, explaining the additional permutation calculation. The rotations and powering used in that calculation preserve the generated group.

For degrees eleven and thirteen the independent program `check_prime_units.py` reconstructs the small-prime polygons with a convex hull and intersects sets of possible factor degrees at the auxiliary primes. It recovers exactly the lists of 89 and 40 triples. For the 123 unit cases the power sums of each candidate are checked using $\operatorname{Tr}(v)=d[v]_0$ in the power basis of the pure field. Newton’s identities then verify integrality of the characteristic polynomial and a constant term of absolute value one for all 649 candidates. The first-digit ranks and projective tests agree in all cases. The witnesses in degree eleven use primes 23, 67 and 89 for 68, 20 and 1 triples respectively. All 34 unit cases in degree thirteen use 53.

The global unit rank is $(d-1)/2$. As in the elliptic argument, attaining this dimension modulo the inert prime gives injectivity on the principal units modulo their $q$th powers. In the parameter chart one needs the two additional independent directions $1$ and $z'(s)/z(s)$ for uniqueness. The independent check scales the latter by its nonzero norm denominator. Proportional solution pairs have the same norm and hence coincide because the degree is odd.

### Six modular cases in degree thirteen

The Frey curve uses the primitive summands $-13,s,13-s$ with $s$ even. The first term is $-1$ modulo 4 and $7\le v_2(ab)\le12$. [Cohen, Section 15.8.1, Theorem 15.8.1](https://doi.org/10.1007/978-0-387-49894-2) gives lowered level $2\operatorname{rad}_{\rm odd}(13ab)=30030$. In particular $2v_2(ab)-8$ is nonzero modulo 13 throughout the range. Negation or translation of the argument gives a fixed twist sign across the five auxiliary primes. The multiplicative cases admit both signs of $q+1$.

For the [Dembélé–Voight description](https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf), see Theorem 3.9 and Section 4 immediately before Example 4.6. The discriminant-13 definite maximal order has class number one by the zero dimension at level 13 and its units act trivially on the projective lines. The resulting module has $(2+1)(3+1)(5+1)(7+1)(11+1)=6912$ coordinates. Conjugation permutes the norm-shell operators and inverts their projective maps, so transposing the action does not change the matrices. The reduction of a simultaneous eigenvector at a prime over 13 is nonzero after local scaling. Its simultaneous eigenvalues lie in the prime field, and matrix ranks are unchanged by residue field extension. Splitting into sixteen spaces uses only the commuting involutions in odd characteristic. The successive kernel test in `brandt.py` is valid even if the reduced Hecke matrices are not semisimple.

In degrees fourteen and fifteen the replacement classes at a zero residue follow by rescaling the side and passing to a prime-degree binomial over the residue field. A nonpower forces a residue degree divisible by that prime. For the degree-fifteen group argument the two possible off-diagonal orbits of size 105 would be interchanged by reversal, contradicting an involution that reverses a pair. Double transitivity gives the required conjugate of complex conjugation moving the fixed letter and interchanging two letters in different seven-cycles. The final counts add to $133560=135135-1575$.

## Derivatives and scope

For the derivative of order $k$ of $1+X+\cdots+X^m$, the index conversion is $d=m-k$ and $n=m+1$. The exceptional pairs in the order $(m,k)$ are $(6,2),(7,1),(9,3),(15,3)$. The fractional linear map has no missing root because $P_{m+1,d}(-1)\ne0$. The first derivative in every degree follows separately from the earlier unrefereed Borisov classification. The unrestricted higher-derivative problem is outside this proof.

## Reproducing the independent calculations

The first command uses standard Python. The second requires python-flint and the four original data-bearing GP files `allthue.gp`, `allthue13.gp`, `units11.gp`, `units13.gp`. It reads literal data from those files without executing GP. Pass the path of their containing directory.

```sh
python -B -S check_sextic_digits.py
python -B check_prime_units.py PATH_TO_CHECKS
```
