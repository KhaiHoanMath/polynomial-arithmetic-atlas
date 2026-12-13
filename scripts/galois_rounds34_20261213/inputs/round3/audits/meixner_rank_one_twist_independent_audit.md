# Independent audit of the unrestricted odd rational-twist obstruction

Audited statement and proof: fractional-trace lemma and rational-twist theorem in `/tmp/atlas-round3/perron/even_second_kind_unit_powers.tex`.

## Conclusion

No gap found. The strengthened theorem excludes every nontrivial odd rational radical twist of a root without any norm, root-size, or local divisibility hypothesis. Monicity, integrality, irreducibility, the real symmetric rank-one representation, the unit-vector normalization, chirality, and Hv≠0 are sufficient exactly as stated.

## Fractional-trace inequality

Chirality and Jv=±v make the odd part of the resolvent quadratic form vanish. The spectral measure of the unit vector gives 0<r(t)<1/t; strictness follows from Hv≠0. The determinant ratio has positive real part and argument arctan(br(t)). The sum of the eigenvalue arctangents differs from it by an integer multiple of 2π, which is zero by continuity and its limit at infinity. The integral representation is correct: integration by parts reduces its constant to the standard integral of u^s/(1+u²), and all integrals converge absolutely for 0<s<1. Strict comparison yields 0<Tr(phi_s(H+bvvᵀ))<b^s.

## A>1

Normalize alpha=A w^ell with A a positive ell-power-free integer. For R=rad(A), the integer C=R^ell/A has positive valuation at every prime dividing R, because 1≤v_p(A)≤ell−1. The equation gamma^ell=C alpha for gamma=Rw makes gamma integral.

In a common normal closure, every conjugate gamma_i is in every prime ideal above every p|R: its ell-th power belongs to that prime and the prime ideal is radical. Therefore the rational integer trace T belongs to each pZ, and R divides T.

Irreducibility identifies the full list of field conjugates with the eigenvalues, and total reality identifies w_i with the unique real odd root of alpha_i/A. Consequently the strict fractional trace yields

    0 < T < R(2/A)^(1/ell) <= R.

The upper inequality remains strict at A=2, so this contradicts R|T in every case.

## A=1

The integral trace T of w is strictly between 0 and 2^(1/ell)<2, so T=1. In the normal closure, Frobenius modulo ell gives T^ell congruent to sum(w_i^ell)=sum(alpha_i)=2 modulo ell times the integer ring. Intersection with Z gives the ordinary integer congruence T^ell≡2 mod ell. Fermat reduces it to T≡2 mod ell, contradicting T=1. The prime is odd; excluding odd prime powers excludes all odd radical exponents greater than one by taking a prime divisor.

This audit concerns the strengthened trace and twist theorems. It does not replace a separate audit of every downstream group-classification step in the Perron manuscripts.
