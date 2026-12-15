# Composition and phase-rigidity literature follow-up

Primary-source audit, 15 December 2026 in the user's timezone. This file supplements the Filaseta and Bary-Soroker–Hokken–Kozma–Poonen checks in `dyadic_littlewood_composition_audit.md`. No historical priority claim is made from the absence of a matching result in a search.

## 1. Filaseta's reciprocal Newman question remains a separate problem

Pradipto Banerjee and Amit Kundu, **On an irreducibility question concerning palindromic non-cyclotomic 0,1-polynomials**, *Integers* **24** (2024), A71, 28 pages; DOI [10.5281/zenodo.13331507](https://doi.org/10.5281/zenodo.13331507). [Primary journal PDF](https://math.colgate.edu/~integers/y71/y71.pdf).

The introduction, journal pages 2–3, explicitly credits Filaseta's 1999 all-input-power irreducibility theorem for irreducible **nonreciprocal** Newman polynomials. Its Conjecture 1 is the remaining assertion for irreducible reciprocal noncyclotomic Newman polynomials. Theorem 1 proves irreducibility after the square substitution when there are fewer than fifteen terms. Thus the reciprocal Newman all-power problem is not settled by the existing Filaseta theorem, and our preservation of reciprocal factors must not be described as irreducibility of those factors after substitution.

The abstract and introductory theorem also state the useful necessary congruence: if an irreducible integer polynomial of even degree becomes reducible under square substitution, then \(f(X^2)\equiv f(X)f(-X)\pmod4\). This is related to, but distinct from, the dyadic support rigidity proved here.

## 2. Reciprocal-factor preservation has a prior unit-circle theorem

Pradipto Banerjee and Amit Kundu, **Factorization of composition of reciprocal polynomials with monomials**, *Journal of Number Theory* **256** (2024), 79–96; DOI [10.1016/j.jnt.2023.09.001](https://doi.org/10.1016/j.jnt.2023.09.001). [Primary publisher page and accessible theorem statements](https://www.sciencedirect.com/science/article/abs/pii/S0022314X23001907).

Theorem 1: if a monic irreducible rational polynomial has a root on the unit circle, every irreducible factor after any positive monomial input substitution also has a unit-circle root, and is therefore reciprocal. Theorem 2: an irreducible reciprocal rational polynomial has at least one reciprocal irreducible factor after every odd input power. The paper notes that its first result generalizes a theorem of Filaseta and Meade about reciprocal Newman polynomials.

The hypothesis is about a **root** of modulus one, not about coefficients of modulus one. Its use of the word “unimodular” has that root-based meaning. The phase-alphabet theorem has a different hypothesis: the base factor is a Hermitian reciprocal irreducible factor of a polynomial with all coefficients in \(\mu_{p^s}\), at length \(p^k\). No unit-circle root was needed in our reduced-denominator proof. We have not established that the two hypotheses coincide, so no containment or novelty claim is justified merely from these statements.

## 3. The finite-field multiplicity tools have classical coding antecedents

James L. Massey, Daniel J. Costello, Jr., and Jørn Justesen, **Polynomial weights and code constructions**, *IEEE Transactions on Information Theory* **19** (1973), 101–110; DOI [10.1109/TIT.1973.1054936](https://doi.org/10.1109/TIT.1973.1054936). [Author-institution record](https://orbit.dtu.dk/en/publications/polynomial-weights-and-code-constructions/) and [institutional full text](https://backend.orbit.dtu.dk/ws/portalfiles/portal/4637283/J_rn.pdf).

Theorem 6.2, journal page 108, is the general finite-characteristic weight-retaining inequality

\[
\operatorname{wt}\bigl(Q(X)(X-c)^M\bigr)
\ge \operatorname{wt}\bigl((X-c)^M\bigr)
\operatorname{wt}\bigl(Q(c)\bigr),
\qquad c\ne0.
\]

When \(Q(c)\ne0\), this bounds the weight of a polynomial from below by the weight of the power corresponding to its exact root multiplicity. The proof uses reduction modulo a prime-power binomial. This is a clear predecessor of the modular support counting used in our proof; neither Hamming weight nor the underlying multiplicity technique should be presented as newly invented.

Guy Castagnoli, James L. Massey, Philipp A. Schoeller, and Niklaus von Seemann, **On repeated-root cyclic codes**, *IEEE Transactions on Information Theory* **37** (1991), 337–342; DOI [10.1109/18.75249](https://doi.org/10.1109/18.75249). [Primary author-institution PDF](https://www.isiweb.ee.ethz.ch/papers/arch/gcasta-mass-inspec-1991-1.pdf).

Section II, journal page 338, sets out the Hasse derivative multiplicity criterion and constructs parity-check rows with entries \(\binom ij\alpha^{i-j}\). These are precisely the type of matrices used in our short Pascal argument. Our proof specializes them to support exponents occupying each residue modulo \(p^k\) once; invertibility of the resulting full Pascal matrix then bounds multiplicity at **every** nonzero root. Combining that bound with the exact reciprocal product, and then with the algebraic-integer trace equality, gives the dilation result. The sources checked do not state that composition theorem.

The manuscript may cite these papers as methodological antecedents while retaining its elementary proof in full. Their results are not needed as unproved inputs to the displayed support argument.

## 4. Search scope

Searches covered Littlewood input composition, strong irreducibility, integral autocorrelation mates, cyclotomic phase retrieval, Hasse derivative support bounds, and repeated-root cyclic codes. No primary source stating the exact \(\mu_{p^s}\), length-\(p^k\), all-positive-input-power Hermitian mate bijection was located. This is a report of the sources checked, not a proof of historical novelty.
