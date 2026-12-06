# Growing dimension over a fixed finite field

**Independent review:** 6 December 2026. **Authored companion deductions:** Khai-Hoan Nguyen-Dang. This report concerns the growing-dimension section of Chapter 33, rather than every finite character-sum table in that chapter.

## Precisely what is proved

Fix an odd prime $p$ and $q=p^r$, with $2\le r\le7$. For each of the classical and inverted Kloosterman sums with $d$ variables, all sufficiently large $d$ distinguish nonzero parameters exactly up to Frobenius conjugacy. The Galois group of each orbit factor is cyclic of the explicitly stated order. The threshold is effective for $r=2$; no effective threshold is claimed in general.

For arbitrary fixed $r$, the notes give a finite procedure for the eventual equality relation in each residue class of $d$. This does not assert that the eventual relation is always Frobenius conjugacy when $r>7$. The general classification and the small-extension theorem have different scopes.

## Review of the proof

The multiplicative Fourier expansion has nonzero coefficients $u_jG_j^d$ that are constant up to the exponential factor when $d$ is fixed modulo $M=p(q-1)$. The ordinary Gauss sums satisfy $v_\pi(G_j)=s_p(j)$. The inverted multiplier $u_j$ is a quotient of two nonzero Gauss sums, or $1/q$, so it is also nonzero and periodic in this residue class. The formulas cover the case where the product character is trivial.

An infinite set of coincidences yields an arithmetic progression by the classical Skolem–Mahler–Lech theorem. Grouping equal exponential bases and applying a Vandermonde matrix forces every grouped coefficient to vanish. Terms of different digit weight cannot belong to the same group. A root-of-unity quotient between two Gauss sums is also excluded whenever an automorphism of the cyclotomic field gives them different digit weights. The proof correctly uses this implication, with its complete list of cyclotomic automorphisms, before separating particular character orbits.

For extension degree two, the weight-one term determines the unordered pair of unit-circle lifts unless the sum is zero. In the zero-sum case the weight-two coefficient cannot vanish: its two terms have incompatible absolute-value ratio. Degree three recovers the product by isolating the norm index and then recovers all elementary symmetric functions from the sum and product. The argument includes $p=3$ and the other small primes in the totient estimate.

Degree four separates the opposite-pair sum and recovers the product unless the four roots form a scalar multiple of $\mu_4$. In that exceptional configuration the weight-four coefficient is a unit at two. Comparing its two possible orientations modulo four forces the two scalar fourth powers to agree, since a nontrivial root of unity cannot be congruent to one modulo four at a prime above two. This establishes equality of the two Frobenius sets.

For degrees five through seven, the signed-digit multipliers in the notes separate enough power sums and the norm. The polynomial identities proving that the chosen multipliers are units have been checked, as have the stabilization arguments for the large-$p$ table columns. The raw signed coefficients are bounded before borrowing; at the specified prime threshold the cyclic borrow pattern is independent of $p$. Consequently one finite column represents every larger prime, rather than being an extrapolation from examples. The remaining small-characteristic certificates recover the Frobenius orbit after a cyclotomic reduction of exact known order.

The general finite comparison procedure uses at most $q-2$ distinct exponential bases. Every root of unity in $\mathbb Q(\zeta_{p(q-1)})$ has order dividing $M$, so distinct bases after taking $M$th powers cannot have a nontrivial root-of-unity quotient. Vanishing at $q-2$ consecutive positions forces identical vanishing; otherwise the zero set is finite by the same recurrence theorem. This proves the advertised eventual procedure without claiming an effective last exceptional index.

The quadratic effective bound uses the algebraic norm of the weight-one coefficient and then a $p$-adic logarithm estimate for the trace-zero case. The absolute values exclude the possibility that the relevant multiplicative expression equals one. If its coefficient is not a local unit, its valuation is already bounded directly; in the local-unit case Yu's theorem gives the required logarithmic estimate.

## Actual replay and source comparison

`review/core/verify_weight_packets.py` was independently executed. Every exact table and finite orbit comparison for extension degrees five, six and seven passed. The captured terminal result is in `kloosterman-weight-replay.log`. The larger direct-sum table in `verify_kloosterman.py` was not freshly replayed in this pass.

The earlier inputs and their scopes were compared with the following primary sources:

- [D. Wan, *Minimal polynomials and distinctness of Kloosterman sums*, Finite Fields Appl. 1 (1995), 189–203](https://doi.org/10.1006/ffta.1995.1015): prior classical degree and distinctness results.
- [Kononen–Rinta-aho–Väänänen, *On the degree of a Kloosterman sum as an algebraic integer*, Theorem 2](https://arxiv.org/pdf/1107.0188): the degree calculation under a distinctness hypothesis.
- [Lin–Wan, *On algebraic degrees of inverted Kloosterman sums*, Finite Fields Appl. 99 (2024), 102477](https://doi.org/10.1016/j.ffa.2024.102477): the prime-field degree theorem, Gauss-sum formula and valuation input.
- [Danyil Kyselov, *Distinctness and Algebraic Degrees of Inverted Kloosterman Sums*, October 2026 preprint](https://arxiv.org/pdf/2610.25443), Theorems 1.1–1.2: small extension and dimension ranges with explicit large-characteristic hypotheses. The full primary PDF was inspected.
- [Xin Lin, *Distinctness of the generalized $n$-dimensional Kloosterman sums*, July 2026 preprint](https://arxiv.org/pdf/2607.04177), Theorems 1–4: degree bounds and trace separation for generalized sums subject to dimension/characteristic restrictions. The full primary PDF was inspected. It does not state the fixed-field, eventually-in-dimension theorem reviewed here.

The scoped eventual theorem is presented as an authored deduction. This review does not certify historical priority. In particular, the earlier prime-field degree theorems and the standard cyclic orbit calculation remain attributed to their sources.
