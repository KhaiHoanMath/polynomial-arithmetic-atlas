# Independent audit: Dickson joint groups

Reviewed `/workspace/scratch/b0b7d3d921a9/factor_research/dickson/dickson_joint_groups.tex`
on 14 December 2026. The reviewer independently checked the field and group
arguments and reconstructed the permutation groups in a separate program.

## Conclusion

No mathematical gap was found in the stated scope. The finite permutation
checks also pass. The theorem is a complete result for the Dickson and source
Möbius families it states; it does not determine the full arbitrary-rational-map
Atlas record.

## Checked points

1. **The single fiber.** The rational map `(u^(2e)+a^e)/(delta u^e)` has
   degree `2e`, with exactly the dihedral deck transformations shown. Its
   natural action on `u zeta_e^j+a/(u zeta_e^j)` is faithful for `e>=3`.
   The finite branch values are the two nonzero values with square
   `4 a^e/delta^2`; at zero the cover is unramified. No extra `sqrt(a)`
   constant is necessary, even when `a` is a nonsquare rational number.

2. **Composita.** Equality of finite branch supports occurs precisely when
   two levels are opposite. Those two spectral fibers share the geometric
   field. All other supports are disjoint. Inductive intersections of Galois
   covers can ramify at infinity only and hence are trivial by
   Riemann–Hurwitz. The same argument keeps the full product after every
   parameter power `T=t^s`.

3. **Arithmetic auxiliary field.** The geometric degree equals the elementary
   degree upper bound `(2e)^r` over the original coefficient field. This
   correctly proves that `k(t,u_i)` is regular over `k`; adjoining the
   needed roots of unity then gives the claimed semidirect auxiliary group.

4. **Root-fixing kernel.** For an unpaired block, a root-fixing element has
   zero rotation and signed multiplier `epsilon*h=1 mod e`. A paired block
   imposes the stronger congruence modulo `2e`. Since `e>=3`, the sign is
   forced and is common to all blocks. The only possible nontrivial kernel
   is the simultaneous inversion/reflection. It is central. The exact
   splitting constants are therefore `k(zeta_M+zeta_M^-1)`. If inversion
   does not fix `k`, that real-cyclotomic generator already generates
   `k(zeta_M)` over `k`, as claimed.

5. **The rational full orbit.** Evaluating the Dickson polynomial at any
   primitive level root recovers `zeta_n`; this forces the full `Q(zeta_n)`
   into the splitting field. The involution kernel fixes it exactly when
   `h=1 mod n`, `h=-1 mod M` is CRT-compatible, namely `gcd(n,M)|2`.
   The formula `[K:Q]=phi(lcm(n,M))/epsilon` includes `n=1,2`, odd/even
   Dickson degree, and nontrivial common cyclotomic divisors.

6. **Factor irreducibility.** The geometric group is transitive at each
   level, and the full cyclotomic quotient is transitive on primitive
   levels of each order dividing `n`. Hence each homogeneous cyclotomic
   factor has exactly one root orbit of degree `e*phi(d)`.

7. **The even-level lift.** With representatives `i=0,...,n/2-1`, the carry
   `c_h(i)` is exactly the sign change between representatives. The formula
   `j -> epsilon_i(hj+c_h(i)+2b_i)` transforms the level with parity `j`
   to its required cyclotomic image. The possible lifts need not provide
   a homomorphic section; the theorem correctly avoids that assumption.

8. **Small degrees and Möbius maps.** Degree one is cyclotomic. At degree
   two, independent simple zero divisors give `C_2^n` and no additional
   constants. A source Möbius transformation preserves every factor degree,
   since none of the original roots is a constant spectral value and thus
   none is sent identically to infinity.

## Independent exact computations

`audit_dickson_permutations.py` constructs rotations, reflections, and
cyclotomic lifts as explicit permutations and computes their orders with
Schreier–Sims. It does not use the predicted order to build the group.

- **63 rational-family cases:** every `3<=e<=9`, `1<=n<=9`. The computed
  arithmetic order agrees with the formula; all root-orbit degrees agree
  with `e*phi(d)` for `d|n`; geometric orbits are exactly the individual
  degree-`e` fibers.
- **340 general-fiber cases:** `3<=e<=8`, up to three independent classes,
  all patterns of paired/unpaired levels, and several cyclotomic subgroups,
  including groups containing and not containing inversion. All group
  orders, kernel factors, and factor orbits agree with the theorem.

Results are stored in `audit_dickson_permutations.json`. These checks are
finite consistency certificates; the unbounded claims rely on the proof.

