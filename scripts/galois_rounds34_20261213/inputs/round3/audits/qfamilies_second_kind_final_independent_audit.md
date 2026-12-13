# Independent final audit: complete second-kind coefficient-two power families

Auditor: basic-hypergeometric research agent, 13 December 2026.

Reviewed the revised even-index article, its quadratic boundary, the strict fractional-trace argument, and the complete exceptional-quartic article. **No mathematical gap found.** Together with the retained odd-index result, these cover every positive second-kind index and every positive input power for both coefficient signs.

## Strong rational-twist obstruction

The determinant-lemma proof of the fractional-trace inequality is sound. The chiral involution makes the scalar resolvent purely imaginary; `Hv!=0` gives `0<r(t)<1/t`. The continuously chosen determinant argument yields the sum-of-arctangents identity without a multiple-of-`2pi` ambiguity. The integral coefficient is correct, giving the strict bound `0<Tr phi_s(H+2vv^T)<2^s`.

The strengthened twist argument is valid for a monic irreducible characteristic polynomial. Normalize `alpha=A*w^ell`, where `A` is a positive, odd-prime-power-free integer in the relevant sense (`0<=v_p(A)<ell`), and let `R=rad(A)`. If `A>1`, `gamma=Rw` is integral because `gamma^ell=(R^ell/A)alpha`. For every `p|R`, all conjugates of `gamma` lie in every prime above `p`, so the rational integer `T=Tr gamma` is divisible by `R`. The trace bound gives `0<T<R*(2/A)^(1/ell)<=R`, a contradiction. If `A=1`, integrality and the trace bound give `T=1`, while Frobenius modulo `ell` gives `T≡Tr alpha=2`, again a contradiction. Irreducibility is used to identify all conjugates with the full matrix spectrum. No local-gcd or house hypothesis is needed.

This removes the earlier restrictions at indices40,364,3280 and all their analogues. The earlier local-gcd audit remains correct but is superseded by this stronger argument.

## Quadratic boundary

For `alpha=1+sqrt(2)`, any odd-prime root in `Q(sqrt(2))` would be a unit of norm minus one whose positive conjugate lies strictly between1 and `1+sqrt(2)`. Its trace would be a positive even integer less than2, impossible. Odd-root descent applies to the cyclotomic compositum. Mixed real signs exclude a square there. Thus the class of `alpha` has full order `m`; the identity `beta=-1/alpha` leaves exactly the diagonal relation. The stated order `2m*phi(2m)/2^[4|m]`, full permutation action, irreducibility and sign reflection all follow correctly.

## Exceptional quartic

Reviewed `/tmp/atlas-round3/perron/quartic_second_kind_all_powers.tex` throughout.

- The explicit seed has group `D8`, with blocks `{a,b}` and `{c,d}`. The products are `A=-2-sqrt(3)` and `A^-1`. The three quadratic seed fields and their characters have conductors12,33,44 exactly as stated.
- The within-block ratio generates the nonnormal quartic root field and has house less than6. An odd-prime root would be totally real with house less than2; Kronecker would make the field abelian, a contradiction. The block unit `A` cannot be an odd-prime power because its putative root in `Q(sqrt(3))` would have an even integer trace strictly between minus4 and minus2.
- `A` is square in `L(zeta_m)` exactly when8 divides `m`. The explicit square root uses `sqrt(-2)`. The four quadratic twists by the maximal abelian seed field have conductors8,24,88,264, all requiring the factor8.
- Without this square, the classes `a,c,A` are independent modulo squares by mixed signs and the separate obstruction for `A`. When8 divides `m`, the classes `a,c,beta` are independent, where `beta^2=A`: a hypothetical square gives a totally positive conjugate norm equal to `±a^e c^f delta`. A within-block flip fixing `sqrt(2)`, or the automorphism fixing the seed and negating `sqrt(2)`, contradicts that positivity. These automorphisms exist because `sqrt(2)` is not in the dihedral seed field.
- Independence lifts to all dyadic exponents using the available roots of unity. The resulting relation module is exactly diagonal, with one additional order-two block vector when8 divides `m`. All odd-primary relations are diagonal.
- The arithmetic identity `sigma(beta)=chi_-8(u)*beta^eta(pi)` yields exactly the additional parity condition on the first block. The pair compatibility conditions, rotation count, field degree and transitivity agree. The coefficient-minus case preserves all products and ratio obstructions.

The complete quartic order is therefore `8*m^3*phi(m)/(b(m)*2^[8|m])` with the precise action in the manuscript, and every power is irreducible.
