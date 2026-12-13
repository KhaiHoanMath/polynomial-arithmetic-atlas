# Independent audit of the two arithmetic manuscripts

**Auditor:** the q-family research agent, independent of the author of the arithmetic chapters.  
**Reviewed files:** `cyclic_cubic_all_powers.tex` and `W_all_powers.tex` in `/tmp/atlas-round4/arithmetic`.  
**Verdict:** **PASS. No mathematical error found.** The review covers the proofs, not just the numerical examples. The exact companion audit script is `audit_arithmetic_independent.py`, with its JSON certificate in the same directory.

## 1. Exceptional cyclic cubic

### Integral basis and full unit group

The integral-basis argument is valid. The discriminant of `u^3-3u+1` is 81, so only 3 could divide the index. The element `alpha=1+u` is a uniformizer of the totally ramified cubic extension of Q_3 because its polynomial is Eisenstein. In a Q_3-linear combination of `1,alpha,alpha^2`, the three summands have valuations in distinct cosets modulo Z. Their minimum cannot cancel; integrality forces each Q_3 coefficient into Z_3. This proves maximality at 3 and therefore the global integral basis.

The logarithmic argument does prove the *full* unit group, rather than only independence of two units. The logarithmic vectors of `u,v` span the complete two-dimensional trace-zero plane: if they were dependent, their span would be invariant under cyclic permutation of embeddings, but a real one-dimensional representation of C_3 is trivial. Translating the logarithm of any unit into the centered parallelogram is legitimate without presupposing a unit-index calculation. The bounds on the three conjugates give `|eta_i|<sqrt(6)` and hence `Tr(eta^2)<18`.

I independently reconstructed the trace and norm from the multiplication matrix of `u` in the basis `1,u,u^2`, rather than assuming the displayed formulas. They agree. Enumerating the 75 triples `(T,B,C)`, with `A=T-2C`, gives exactly the fourteen signed units displayed in the manuscript: `±1`, `±u,±v,±w`, and their inverses. The strict inequality on the trace matters and was retained. The determinant-one exponent matrix for the three roots relative to `alpha,u,v` is correct, including the sign in the third root. Thus the roots modulo sign form the asserted full S-unit basis.

### Central conjugation and the relation module

The central-conjugation step is correct. If `gamma^m` is in L, every automorphism of K/L sends `gamma` to a root of unity times `gamma`. Since conjugation is central, the factors cancel in `gamma*bar(gamma)`, which is therefore in L. Applying the S-unit basis to its mth power gives `m | 2e_i` for each exponent separately.

For even m, a half-exponent relation is genuinely equivalent to a square relation: if `P^(m/2)=gamma^m`, then `gamma^2/P` is in `mu_(m/2)`, whose square root lies in `mu_m`. Absorbing this root of unity gives an actual square root of P in K. This is the precise root-of-unity detail needed by the argument.

The sign obstruction is also correct. For a real `P=beta^2` in a field with central conjugation, `bar(beta)=±beta`; every Galois conjugate of beta retains the same alternative. Hence all conjugates of P have the same sign. The three cubic root sign vectors have their single negative coordinate in different positions. Their subset products have constant sign exactly for the empty subset or the full subset; reflection adds only a common sign. Consequently the only nonzero relation can be the diagonal half-vector.

The norm is `-3 epsilon`. The odd-degree extension L cannot introduce a new quadratic subfield into its cyclotomic compositum, so the conductor tests for `sqrt(-3)` and `sqrt(3)` are respectively `3 | m` and `12 | m`. Together with evenness this yields exactly the stated kappa table. The real ninth cyclotomic field has conductor 9; the compatibility `a=nu(u)` is consistent with the specified root order because exponent 2 on zeta_9 sends `u` to `v` and `v` to `w`.

The Kummer degree, all arithmetic root actions, and the parity character therefore follow. As an additional independent check on irreducibility, both displayed full polynomials are Eisenstein at 3 for every positive m. No change to the manuscript is needed, since its transitivity proof is valid as well.

## 2. Fourth-kind powers and reflected third-kind companions

### Resolvent bound and odd radical twists

The Mellin integral has the correct positive factor. Integration by parts gives `pi/(2s cos(pi s/2))` for the scaled arctangent integral. In the determinant lemma the ratio is `1+B a(t)+i B b(t)`, with the correct sign. Its argument is strictly between zero and `arctan(B/t)`. There is no missing multiple of 2pi: the continuous arguments agree at infinity, and their difference remains an integer multiple of 2pi on the connected positive t-axis.

The endpoint matrices and cofactors are correct, including n=2. The real and imaginary parts of the endpoint resolvent have exactly the signs claimed. The inequality `a_n+a_(n-2)=t a_(n-1)+2a_(n-2)` is strict. Removing the simple root 1 and reflecting preserve the required nonzero fractional interval. Endpoint Rayleigh quotients supply roots below -1 and above 2, ensuring mixed signs even after removing 1.

The rational-twist lemma is valid. A rational multiplicative coefficient can be reduced to a positive integer A with prime exponents in `[0,l-1]`, because l is odd. For `gamma=rad(A)w`, the lth power is integral and divisible by every prime dividing `rad(A)`. Hence every conjugate lies in each prime above p, the integral trace is divisible by p, and `rad(A)` divides the trace. The strict fractional trace then contradicts integrality of the quotient.

### Ratios, higher powers, and constants

Odd-root descent from K to a real subfield of L is justified: an irreducible odd-prime binomial over L would give a normal extension inside the abelian extension K/L, yet the field generated by the real root cannot contain its nonreal companions. Once in L, normality of L/E and total reality force the unique real root into E. The prime-binomial reducibility argument via a proper factor's constant term is sound.

The real roots of all ratios give the stated Hilbert-90 cocycle, and the displayed sum construction has the correct inverse convention. The stabilizer fixes the resulting b, so the contradiction really occurs inside Q(alpha). For squares, mixed signs and two-transitivity provide ratio conjugates of both signs when d>=3. A non-lth-power has full order modulo l^a-th powers because `mu_(l^a)` supplies the required root-of-unity absorption. Subtracting a transposition therefore makes every radical relation diagonal.

The separate d=2 argument is necessary and correct. The roots of `Y^2-Y-3` have valuation pairs `(1,0)` and `(0,1)` at the two primes over 3 in Q(sqrt(13)). Central conjugation leaves only half-exponent possibilities; opposite root signs exclude the individual ones. The only surviving possibility is the diagonal square root of -3, exactly as the table uses.

The discriminant is odd by the trace substitution in characteristic two. The compatible subgroup of `S_d x U_N` has commutator A_d, also for d=3,4, so the maximal abelian field of the compositum is indeed `Q(sqrt(D),zeta_N)`. The quadratic-character criterion includes the necessary second alternative. The norm calculation correctly excludes all rational radical orders beyond 2 for c=±3, using central conjugation and the rationality of `|c|^(2/r)`. The c=-1 table correctly handles the extra 2-primary root of unity when N=2m. The exact base compatibility and norm character account for all lifts, and the final action is faithful when the cyclotomic factor is included.

### Complete seed appendix

I reviewed the entire appendix, including its potentially delicate 3-adic step.

* The reciprocal identity and derivative identity are correct. The path matrix has precisely one trace root above 2, all other roots in (-2,2), and simple spectrum. The root-of-unity mean argument identifies only the primitive sixth roots beyond the forced root 1. The inside/outside root argument plus Kronecker proves irreducibility of the reciprocal residual and hence of the trace residual.
* Outside 3, the derivative identity implies at most one double trace root in residue characteristic different from 2. If an endpoint is involved, the lift has multiplicity at least four for a multiple trace root, contradicting the degree-two remainder; the special coefficient `X-2` does not create an exception. Characteristic two is already separable. Thus the inertia assertions used for the transposition graph are justified.
* For `3 | n`, the factorization `(X+1)(X^q-1)^(3^b)` gives exactly the endpoint cluster degrees `(3^b+1)/2` and `(3^b-1)/2`. At a nonendpoint Teichmuller lift, `F(zeta)=3(zeta-1)` makes the translated cluster Eisenstein. The trace map is a local isomorphism there. The derivative valuation is 1, except for the b=1 zero-trace cluster where it is 4/3; the zero Teichmuller trace is exactly zero, so the asserted `v_3(y)=1/3` is valid.
* The endpoint clusters are tame; at b=1 the second is degree one. Their constants and the derivative bounds give the claimed normalized-different estimates. The fixed field of a transposition block is a subfield of a root field, unramified outside 3, and has root discriminant at most `3^(4/3)`.
* The minimum-discriminant bounds eliminate degrees 4 through 7. Minkowski eliminates every degree at least 8; the monotonicity argument via successive differences is correct. A quadratic real field cannot be unramified outside 3. A surviving cubic would have discriminant 81, hence be cyclic and totally ramified at 3 with normalized different 4/3. This is incompatible with the tame endpoint place of the ambient root field. The block graph is therefore connected and the seed group is S_d.

The listed minimum discriminants were independently verified in **Prasad--Yeung, _Fake Projective Planes_, §6.1**, primary author/arXiv PDF: <https://arxiv.org/pdf/math/0512115#page=27> (also <https://sites.lsa.umich.edu/gprasad/wp-content/uploads/sites/1346/2024/08/fpp.pdf>). Their values are exactly 49, 725, 14641, 300125 and 20134393 in degrees 3 through 7.

## 3. Exact additional checks

The independent script derives the unit trace/norm via multiplication matrices and enumerates all 75 candidates. It verifies the root-basis relations, the cyclic order of conjugates, the W derivative identity and endpoint values through n=60, squarefreeness modulo two, exact real root counts through n=25, all residue-cluster multiplicities at indices divisible by three through 60, and the integer inequalities used in the root-discriminant argument. These are transcription checks accompanying the proof audit, not substitutes for the unbounded arguments.

## 4. Optional exposition only

No correction is required. For ease of reading, the cubic manuscript could add the one-line explanation that `mu_m` contains square roots of `mu_(m/2)` when converting a half-vector relation to a square relation. It could also mention the immediate Eisenstein irreducibility check. The W appendix could explicitly note that the tame endpoint ramification index is prime to 3, which by itself already contradicts containment of the totally ramified cyclic cubic. These are clarifications, not gaps in the current proof.
