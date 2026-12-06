# Additional Chapter 40 structural review

**6 December 2026.** This review checks the finite-field division criteria and selected neighboring generic group arguments. It proposes no new theorem and no change of status. The Bluher section has its own detailed audit and replacement.

## Elliptic division polynomials over finite fields

The prime-to-characteristic irreducibility classification at prime levels, 4 and 6 survives independent review. The prime-level primitive-quadratic condition is exact even after quotienting by signs: for odd $\ell$, $(\ell^2-1)/2$ is even, so every generator exponent modulo that quotient is coprime to $\ell^2-1$. Thus a generator of the signed quotient lifts to a primitive element of $\mathbb F_{\ell^2}^{\times}$.

At level 4, the nonsplit algebra modulo 4 has twelve units and six sign classes. Cayley–Hamilton shows that the class of Frobenius has order six precisely when $t$ is odd and $Q\equiv3\pmod4$. At $2\ell$, the cycle lengths 3 and $(\ell^2-1)/2$ can be coprime only for $\ell=3$, giving the stated level-six conditions. The order bounds at odd prime squares, at 8, at two distinct odd primes, and at $4\ell$ all strictly fall below the required root count. They exhaust the remaining composite levels.

The fixed-point formula handles $N=2$ correctly: the two sign kernels coincide, while a sign class has one representative. Möbius inversion removes all lower-order points. For $N>2$, the two signs give disjoint possibilities on primitive points, so the same displayed factor of one-half is correct.

The characteristic-power criterion uses the étale cyclic part of ordinary torsion; the supersingular polynomial is the constant one. At mixed levels the distinction between one common sign and two independent signs is retained. When both signs are distinct, transitivity on the two signed factors and coprime lengths leaves a two-point fiber; the condition $\epsilon^s\ne\delta^r$ is exactly what makes that fiber part of a single orbit. The cases $p^a=2$ and $m=2$ correctly omit that extra test.

These are deductions from the Frobenius action on torsion. The source for the standard inputs remains Sutherland's [elliptic-curves lectures](https://math.mit.edu/classes/18.783/2025/), together with the prime-index literature cited in the chapter. No claim was made to have rerun the archived thousands of division-polynomial computations during this additional review.

## Generic Legendre division

The projective monodromy is the image of $\Gamma(2)$ modulo the common sign. The two displayed elementary generators may be replaced by their inverses without changing the group; this handles choices of loop orientation. The cited Corvaja–Tsimerman–Zannier source prints the two generators immediately after equation (2.1), on printed p. 10. Its published version is [doi:10.5802/aif.3783](https://doi.org/10.5802/aif.3783), first published 26 March 2026.

For odd levels the reduction is the full linear group arithmetically and the full special linear group geometrically, both modulo signs. For even levels the rational two-torsion imposes the stated identity reduction modulo two. The Weil pairing supplies the full determinant quotient. The three parity classes give exactly the three irreducible factors.

The individual-factor kernel at $4\mid N$ has the stated order four arithmetically and two geometrically. After normalizing $Ae_1=e_1$, its matrices have $2b=2(d-1)=0$. The test on $e_1+2e_2$ forces the positive sign modulo four, and the converse fixes every vector in that parity class. At $N=2m$ with $m$ odd, the action on each factor is faithful after the common-sign quotient.

## Drinfeld division

The generic group is an existing theorem of Florian Breuer, not a new atlas theorem. The precise input is *Explicit Drinfeld moduli schemes and Abhyankar's Generalized Iteration Conjecture*, Journal of Number Theory **160** (2016), 432–450, [doi:10.1016/j.jnt.2015.08.021](https://doi.org/10.1016/j.jnt.2015.08.021), **Theorem 6 in §5**, [author manuscript](https://arxiv.org/abs/1503.06420). Its hypotheses exactly match an arbitrary field containing $\mathbb F_q$ and algebraically independent $T,a_1,\ldots,a_{r-1}$, with top coefficient one.

The primitive-vector orbit and degree are correct. At a finite-field specialization in characteristic prime to the level, Frobenius is linear over $A/M$. For rank at least two, a single orbit at a prime level is precisely a Singer cycle, equivalently a primitive degree-$r$ characteristic polynomial. The lifted order bound $p(|P|^r-1)$ at $P^2$ is smaller than the primitive-vector count $|P|^r(|P|^r-1)$. Distinct prime factors have noncoprime required orbit lengths, since both are divisible by $q^r-1>1$. Thus composite levels cannot be irreducible. The separate rank-one Carlitz statement correctly avoids applying this obstruction in rank one.

## Further checks without changes

The following arguments were also checked for sign, orbit and constant-field issues:

- The generic unicritical preperiodic factor labels are grouped arithmetically by the exact order of the nontrivial $d$th root of unity. The graph automorphism count has exponent $\nu(d^{m-1}-1)$ because this is the number of nonperiodic vertices in levels one through $m-1$. The multiplier-distinctness argument at a center with critical point of exact period $n$ gives a simple zero of the multiplier polynomial, as required.
- The period-three cyclotomic sign-independence argument uses the invariant vector of the regular module of a finite 2-group correctly. Its rational norm obstruction includes the special order $k=2$; the higher-order norms are positive by conjugation. The extension of the argument to the seven odd parts uses coprimality of the norm with the odd conductor to exclude the additional quadratic subfields.
- For multiplication Lattès maps, the generic exact-period factor levels are precisely those with first signed order $n$. The two irreducible full-polynomial cases $(d,n)=(2,1),(2,2)$ follow from the active levels 3 and 5; the comparison of $d^n-1$ with $d^{n-1}+1$ correctly isolates the second exception.
- In the degree-72 generic Weber equation, the Kummer valuation lattice has elementary divisors 1 and 3. The resulting kernel order is $24\cdot8=192$. The condition on the sum of the three shifts is the Galois action on $\sqrt2$ and must be retained arithmetically. The geometric semidirect product follows because zero shifts realize every permutation of the three blocks.
- The Hessian-map module argument correctly uses the common multiple of all active ideals. For the $x$-coordinate quotient, the rational two-torsion gives the congruence-one subgroup modulo 2; passing from the full Weber quotient back to signs introduces no missing image. The three residue labels at 2 prove reducibility for the $L$ map even after conjugation, which can combine at most two of the corresponding $K$-orbits.
- For the tetrahedral and octahedral covers, the recovery of $i$ from roots is explicit. Conjugation acts by an inner automorphism of the geometric group in both rational forms, so a central involution splits off. This correctly distinguishes their arithmetic direct products from the different rational tetrahedral form supplied by the Hesse pencil.

No mathematical correction to these neighboring statements was identified. This report records a critical reading of their uniform arguments; it does not certify historical priority or replace the sources cited in each chapter section.
