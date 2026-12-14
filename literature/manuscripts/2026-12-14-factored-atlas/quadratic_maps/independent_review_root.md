# Independent review of the quadratic rational-map theorem

Reviewer: parent research agent. Date: 14 December 2026.

Reviewed `quadratic_zero_shape_chapter.tex` in full, including all arithmetic
cases and the normalization linking the product to big q-Laguerre.

## Conclusion

The statements and proofs are correct in the stated characteristic-zero
coefficient field containing q, D, U and V. The argument determines the
entire joint permutation group, all factor multiplicities, geometric
reducibility, arithmetic reducibility, and exact constants. It does not
assume that the two branch values belong to the coefficient field.

## Critical points checked

1. For a coprime degree-two rational map, U-ZV is primitive and irreducible
   over the algebraic closure's rational function field. Its discriminant
   is therefore linear or squarefree quadratic. A constant or repeated-root
   quadratic discriminant would contradict irreducibility.
2. Degree is exactly two over k(t), even when the leading coefficient
   vanishes at some numerical t. Such special values do not reduce the
   degree over the function field.
3. When both branch values are finite and nonzero, each discriminant is an
   edge. Every vertex has degree at most two because the levels Dq^j are
   distinct. Thus even-valence relations are precisely whole cycle
   components; open chains yield no relation. This includes parallel
   edges, which are cycles of length two.
4. A geometric square polynomial is its leading coefficient times the square
   of a unique monic polynomial over k. This justifies descent of every
   cycle product even if its branch values are not individually k-rational.
5. In a cyclic orbit of order ell with step h, retaining indices 1,...,r
   leaves exactly max(0,r-ell+gcd(ell,h)) complete cycles. Their supports are
   disjoint, and all have the same length. This proves the rank and
   the parity constraints.
6. Every complete cycle contributes the same arithmetic class kappa^L.
   Consequently several odd cycles introduce one constant square class,
   not one independent constant class per cycle.
7. The two-branch set {0,infinity} needs its own arithmetic treatment. For
   odd s, adjacent discriminant ratios recover sqrt(q), so the constants
   may grow even though the geometric group is only C2. For even s, the
   entire splitting extension is constant, and the square classes of
   lambda Dq and q determine both factorization and group. The chapter
   includes these distinctions explicitly.
8. A finite elementary abelian 2-extension has a constant subextension of
   the same exponent. Accounting for all constant quadratic subfields
   therefore accounts for the entire constant field.
9. The normalized big q-Laguerre recurrence at second shape zero indeed
   reduces to p_(n+1)=(Y-a q^(n+1))p_n. No singular hypergeometric series is
   evaluated at a root of unity; the polynomial continuation is specified.

## Hand-checked boundary examples

* U=X^2+2, V=X, q=-1: the two discriminants are t^(2s)-8, so the pair has
  one regular quadratic splitting field, including conjugate branch values
  +/-2sqrt(2).
* U=X^2+2, V=X^2-2, q=-1: Delta=8(Z^2-1). The even cycle gives no extra
  constant field despite the nonsquare leading coefficient 8.
* U=X^2-2omega, V=X^2-2, q=omega primitive cubic: the discriminant product
  is 512(t^(3s)-1)^2, so sqrt(2), and only that additional constant square
  class, occurs.
* U=X^2, V=1, q=2, D=3, s=2: the joint field of X^2-6t^2 and X^2-12t^2
  is Q(sqrt(2),sqrt(3))(t), with trivial geometric group and arithmetic C2^2.

No correction to the mathematical statements was required.
