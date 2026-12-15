# Independent audit: local arithmetic of arbitrary input powers

14 December 2026 UTC / 15 December 2026 Asia–Shanghai. The splitting, different, index, and P-residual ideal formulas below are correct. No gap was found.

## Hypotheses

Let A be a monic irreducible Rudin–Shapiro residual with signed unit constant coefficient, degree d, and root alpha. Put K=Q(alpha). All A(X^r) are now irreducible. Write r=q m, q=2^a, m odd; choose beta^r=alpha and put K_r=Q(beta).

The h base completions L_j at 2 have residue field F_2 and ramification degrees e_j=c 4^j (0<=j<h), where c=3 at even levels and c=6 at odd levels. In each L_j, alpha−1 is a uniformizer. Thus d=sum e_j. These are the already proved descending height-one Newton-side consequences, with the forced central root removed.

For each divisor t of m let f_t=ord_t(2), with f_1=1.

## Complete splitting above 2

The odd-power map on 1+p_(L_j) is bijective. Hensel gives a unique a_j in that group with a_j^m=alpha, and v_(L_j)(a_j−1)=1 because (a_j^m−1)/(a_j−1) reduces to the unit m. All roots of X^m−alpha are zeta a_j, zeta in mu_m.

Roots of odd order are unramified over Q_2. Since L_j is totally ramified, adjoining a primitive t-th root gives an unramified extension of L_j of degree f_t. There are phi(t)/f_t Frobenius orbits of such roots.

The q-power map permutes mu_m. Choose eta in the same unramified cyclotomic field with eta^q=zeta. A root beta with beta^q=zeta a_j becomes b=beta/eta, satisfying b^q=a_j. The polynomial

    (Y+1)^q−a_j

is Eisenstein: its constant term has valuation one, every intermediate binomial coefficient is divisible by 2, and it is monic. Therefore each orbit supplies one further totally ramified extension of degree q.

Consequently, for each j and t|m there are exactly phi(t)/f_t primes of K_r, each with residue degree f_t and ramification degree q e_j over Q_2. The sum of their degrees is sum_(j,t) phi(t) q e_j=r d, so the list is exhaustive.

At every such prime beta^m−1 is a uniformizer: beta=eta b, eta^m=1, and b^m−1 has the same valuation as b−1. Equivalently beta^m−1 is a root of the Eisenstein polynomial (Y+1)^q−alpha over L_j.

## Different, discriminant, and index

Let delta_j be the different exponent of L_j/Q_2, using the normalized valuation on L_j. Adjoining zeta is unramified. The Eisenstein generator b−1 generates the relative ring of integers; its polynomial derivative is q b^(q−1). Thus the relative different exponent of the degree-q extension is a q e_j. The tower formula gives total local different exponent q delta_j+a q e_j.

Multiply by residue degrees and sum over the exhaustive prime list. Since sum_(t|m) phi(t)=m, this gives

    v_2 Disc(K_r)=r v_2 Disc(K)+a r d.                 (1)

For monic A with unit constant term, the composition discriminant formula gives

    v_2 Disc(A(X^r))=r v_2 Disc(A)+a r d.              (2)

Subtracting (1) from (2), and using the square of the order index in the polynomial discriminant, yields

    v_2[O_(K_r):Z[beta]]=r v_2[O_K:Z[alpha]].          (3)

The audited base index is I_base=(c/9)(4^h−1−3h), so the right side is r I_base. Odd divisors of r contribute unramified factors at 2, with no additional different term.

## Global principal ideals for P residuals

For the P residual A, A(1)=2^h. The residue of beta at a prime indexed by t has exact order t. Hence beta−1 is a unit except at the h primes with t=1, where it is a uniformizer. Moreover its absolute norm is |A(1)|=2^h, already accounted for by those primes. Thus

    (beta−1) O_(K_r)=product_(j=0)^(h−1) p_(j,1).     (4)

Every prime above 2 has valuation one on beta^m−1. The resultant with X^m−1 gives

    |N_(K_r/Q)(beta^m−1)|=|A(1)|^m=2^(h m),

because A(zeta^r)=A(1) whenever zeta^m=1. The product of the norms of all primes above 2 is also 2^(h m). Therefore no other prime divides this ideal, and

    (beta^m−1) O_(K_r)=product_(p|2) p.               (5)

In particular the radical of 2 is principal. Formula (4) includes only the t=1 primes, whereas (5) includes all primes above 2; this distinction is necessary when m>1.

The ideal formulas use A(1)=2^h and are asserted only for P residuals. Splitting, different, and index formulas apply to either residual after its base uniformizer property is established. For the Q residual, the known relation to P by X -> −1/X gives that property: if u−1 has valuation below v(2), then −u^(−1)−1 has the same valuation, since u+1=(u−1)+2.
