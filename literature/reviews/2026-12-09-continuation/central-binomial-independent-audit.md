# Independent audit of central-binomial complete-group exposition

Read the complete proposed HTML against Taylor v3 Theorem D, Propositions 4.12–4.13 and Lemma A.3; also read the primary statements of Müller Theorems 3.2–3.3 and Ramaré–Rumely Theorems 1–2. Wei v2 Theorem B and its method-attribution paragraph agree with the credit in the chapter. No substantive mathematical gap found.

## Prime-supply constants

Ramaré–Rumely's results really bound max_{1≤y≤x}|θ(y;12,ρ)−y/4|. It is therefore legitimate to use the same x=V bound at both U and V; the interval crossing 10^10 causes no gap. For V≤10^10 the two errors total 4.144 sqrt(7n/4)<5.5sqrt(n)≤0.0055n at n≥10^6. The main term is n/16=0.0625n, leaving more than 0.057n. For V≥10^10 the two large-range errors are 2·0.004560·V/4=0.003990n, leaving 0.058510n, stronger than required.

Dividing by log V<L+0.56 gives more than 0.0547n/L because L>13.8 and 0.057L>0.0547(L+0.56). The two residue choices make j coprime to six. If d is coprime to six, d|j selects exactly one reduced class modulo12d; otherwise no selected index is divisible by d. Applying Brun–Titchmarsh with interval length n/4 and modulus12m gives exactly n/[8φ(m)log(n/(48m))]. The condition n/4>12m holds for m≤sqrt n at the stated cutoff.

At L=13.8, the three ratios to n/L are bounded by:

- m=5: L/[32(L−5.49)]<0.052;
- 7≤m≤100: L/[48(L−8.48)]<0.0541;
- m>100: L/[96(L/2−3.88)]<0.048.

Each decreases as L increases. In the third case φ(m)≥sqrt m for odd m, so its even integer value is at least12. The larger-factor count is sqrt n/48+1; at n=10^6 its ratio to n/L is less than14(1000/48+1)/10^6<0.00031, and both normalized terms decrease thereafter. The worst forbidden count 0.05441n/L is strictly below the available0.0547n/L. The index interval n/2<j<n−sqrt n is immediate at this cutoff. Thus the infinite prime supply is valid for every n≥10^6.

## Group classification

For a two-cycle permutation in a block system, either there are two block orbits, forcing the block size to divide each point-orbit length, or there is one block orbit, forcing the number of blocks to divide each length. The condition on unordered factorizations n=mr therefore rules out all systems.

After primitivity, Müller3.3 is used with shorter length k=n−j. For n>64 and sqrt n<k<n/2, the affine cases k=1,4,p are impossible: in the p-case n=p^e with e≥2, so p≤sqrt n. Sporadic affine cases have degree at most25. Almost simple nonnatural cases have k=1 or n/2, except degrees≤24. Product action has square degree r² and both cycle lengths divisible by r; the hypothesis at n=r·r excludes this case. No classification case is omitted.

The small-degree applications also agree with the primary list. A primitive group with an (n−1)-cycle in degree10 has no nonalternating case in Müller3.2. Degree12's extra shorter length3 and degree24's extra shorter length4 are absent from the corresponding proper cases of Müller3.3. The coprime two-cycle witnesses elsewhere isolate a long and a short cycle. The long cycle plus gcd(n,j)=1 gives primitivity by the block argument; Jordan–Marggraff applies to the isolated short cycle. The degree6 finite-field factorization gives a transposition after cubing, and the5-cycle gives double transitivity.

## Local and algebraic details

The affine formula has no vanishing scalar for nonintegral s. At an odd prime p>n exactly one denominator2j+1 has valuation1 and all binomial multipliers are units. Each Newton side has slope denominator equal to its width; every factor containing a root on that side has degree at least that width. Hence there are exactly the claimed irreducible local factors, not merely factors whose degrees divide the widths. They are totally ramified and tame; the same inertia generator produces both cycles. The argument remains valid after an unramified local base extension.

Ramanujan's two primes yield incompatible proper factor degrees; an endpoint indexj=n is already an irreducibility witness. The reciprocal polynomial is monic integral. The discriminant derivative-product calculation yields exactly (-1)^{n(n−1)/2}s(n+s)^{n−1}b_n^{n−2}. Its even-degree squareclass is the displayed (-1)^{n/2}(2n+1). The parity condition is automatic when2n+1 is an odd square, giving precisely n=2r(r+1). Odd-degree two-cycle inertia is odd. Dedekind and Chebotarev therefore give the reduction criterion and density1/n; an irreducible finite-field reduction cannot hide at a discriminant prime because finite fields are perfect.

The number-field degree6 repair is sound when the intersection is stated as L∩F^gal. Prime13 is unramified in F^gal and has an odd6-cycle in inertia ofL/Q, so that inertia lies in the normal subgroup fixing the intersection. Every proper normal subgroup ofS6 lies inA6; the intersection must beQ. All other local witnesses lie above n≥R_F and remain available overF.

## Two wording clarifications sent to the parent

1. In the local-factor setup require an **odd** prime p>n, or say n≥2 there. The unused pair(n,p)=(1,2) otherwise makes j=(p−1)/2 nonintegral. All proof applications already use odd primes, and n=1 is treated separately.
2. Explicitly write E=L∩F^gal in the degree6 paragraph. Normality is assured for that intersection, not automatically forL∩F ifF is non-Galois.

These are clarifications, not objections to the all-degree theorem. The chapter accurately presents Nguyen-Dang's existing public theorem, while preserving Wei's prior irreducibility, eventual-group, and method credit. No new general-method attribution is warranted here.
