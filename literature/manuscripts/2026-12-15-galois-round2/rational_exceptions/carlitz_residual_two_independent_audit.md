# Independent review: Carlitz quadratic residual at every shift

**Verdict: PASS.** Reviewed `root_blocks/carlitz_quadratic_residual_all_shifts.tex` in full. No mathematical correction was required.

The two quadratic branch values are reciprocal, off the unit circle, and have different moduli. The exceptional residual shift has modulus greater than one. These conclusions use only the nonreal, nonzero value of `(q+1)/(q-1)` for a unit complex root other than `1,-1`.

The unit-norm lemma is correct. If both nonzero norm roots were on the unit circle, their sum and product imply `q(B-1)=B^2`; the unit-length conditions then force `B^2-B+1=0`, hence `q=1`. At `B=q`, the only remaining unit-length possibility has primitive order twelve and norm root `+i` or `-i`, whose twelfth power is one, not minus one.

The private-full lemma is also complete. Four or more equally sized roots cannot be covered by two norm roots and at most one seed branch. At order three, the two norm roots must be the other two cyclic rotations; coefficient comparison and `(q+1)^2=q` give the stated contradiction. A repeated norm root only makes coverage less possible.

Every joint normal-closure argument identifies the entire quotient killed. A private full coordinate inertia kills the full radical kernel by cyclic conjugation, and a private seed inertia kills the remaining top cyclic group. At a nontrivial root shift, a residual transposition with zero phase sum kills the top involution and identifies the two coordinate rotations. The remaining quotient is exactly the cyclic norm character; the private simple norm zero kills its generator. This remains valid if that zero also branches in the quadratic seed.

At `B=1`, the two nonzero branch sets are disjoint. Their intersection therefore has branch support only at zero and infinity and is a pure cyclic parameter extension. Reapplying the individual classification after a further parameter power gives the exact maximal such subfields. Their intersection degree is `d/lcm(h_ell,h_2)`, and the resulting joint order simplifies to `2*ell*d^(ell+1)/gcd(d,s*gcd(ell,2))`.

The arithmetic norm gluing has no missing root of unity. With `M=2/e`, `L=ell/e`, the product ratio `P^M/Q^L` lies in `mu_d`; the coprimality of `M,L` makes its normalization to one possible. The stated Bezout exponents yield `P=Theta^L`, `Q=Theta^M`, and exactly the stated rational-in-the-coefficient-field constant `C`. The phase equations count the complete geometric degree for each constant automorphism.

One additional check on constant completeness is useful: `h_ell` divides `g*L`, and `h_2` divides `g*M`. Thus the individual norm constants are the integral powers `lambda^(g*L/h_ell)` and `lambda^(g*M/h_2)`. Both already lie in the claimed joint constant field. There is no independent leftover cyclotomic or norm radical.

The individual residual proof also covers its potentially delicate shift `B=q`: its two indicated nonzero inertia images generate the abelianization `C_d x C_2`, so no pure parameter quotient survives. At `B=1`, the local inertia bound on the rational conic and the visible power of the parameter give matching intersection degrees. All factor degrees and multiplicities follow from the proved transitive component groups and the root-of-unity recurrence identity.

The stated arithmetic scope over a coefficient field `k` correctly retains the explicit constant radical group `Gal(K/k)`; the theorem does not claim an unevaluated radical degree is a uniform numerical integer for unspecified `k`.
