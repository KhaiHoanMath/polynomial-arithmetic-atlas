# Independent audit: prime-characteristic and cyclotomic-phase extension

15 December 2026 Asia/Shanghai. Audited source: research/round3/sparse/prime_phase_dilation.md. No gap found in Sections 1–3.

In characteristic p, N=p^k gives (X−1)^(N−1)=sum_(j<N)X^j. The sign is correct for odd p because N−1 is even. Multiplicity at 1 and reduction modulo (X−1)^(qN) give the claimed disjoint-block form. Equality of weights forces one original term in every occupied residue class; this holds in any characteristic because multiple contributions to a class would strictly lower occupied-class count. The constant term forces block shift zero.

For i<N, expansion modulo T^N gives binomial(n_j,i)=binomial(j,i). The Pascal matrix is triangular with diagonal one, and a nonzero evaluation point supplies invertible row and column scalings. Thus all nonzero-root multiplicities are at most N−1. Reciprocal multiplicities adding to 2(N−1) force equality individually, including self-inverse roots. Comparison gives the correct scalar condition c^2=1.

Over K=Q(zeta_p), a nonzero integral coefficient contributes at least p−1 to Tr(a conjugate(a)), by AM–GM and its nonzero integral norm. The central autocorrelation coefficient bounds support by N. Endpoint units preserve degree modulo (1−zeta_p), where conjugation is trivial and input coefficients reduce to one. The characteristic-p theorem gives N surviving residues, exhausting both support and trace budgets. Equality forces absolute value one at every embedding and hence roots of unity by Kronecker. Their common residue forces the same coset mu_p or −mu_p when p is odd. The theorem correctly restricts the input alphabet to mu_p; arbitrary mixed signs in mu_(2p) would not have the required common input reduction.

No UFD property is needed for the factor theorem. Monic factors of an integral monic polynomial lie in O_K[X] by integral closedness, and their constant terms are units. Hermitian reversal is integral and produces the exact autocorrelation mate. Coprimality of A and A-dagger survives substitution by Bezout; hence V-dagger/V is reduced. A reduced expression for H(T)/F(T) stays reduced after substitution, so denominator uniqueness forces V to be a polynomial in X^r up to a scalar. Polynomial division then descends the proper factorization to A.

The theorem establishes strong irreducibility of non-Hermitian-reciprocal irreducible factors over the stated field. It does not classify arbitrary base factors or complete another original Partial row by itself. Historical priority was not assessed.
