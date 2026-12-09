# Audit of the three complete half-integral sequences

## Exact statement

For every integer (n\ge1), the polynomials

\[
B_{a/2,n}(x)=\sum_{j=0}^n(a/2)_j x^j/j!,\qquad a\in\{-1,3,5\},
\]

are irreducible over \(\mathbb Q\). Their natural Galois groups are:

- \(a=-1\): \(S_n\) in every degree.
- \(a=3,5\): \(A_n\) exactly when \(n=2a r(r+1)\), \(r\ge1\); \(S_n\) otherwise.

No arbitrary-number-field or unrestricted-rational-parameter all-degree assertion is made.

## Source comparison and attribution

1. **Wei, second deposited version**, DOI `10.5281/zenodo.23115023`, deposit 3 October 2026, PDF dated 1 October 2026. Theorem D(i), p. 4, proof §4.1, p. 9, already proves all-degree irreducibility at (a=3,5). His notation is (J_n(x,y)), with (y=a/2-1). The square-root case (y=-3/2) is outside that theorem. Theorem A and §§2,6,8–9 supply the earlier eventual two-cycle method. Proposition 5.1 supplies the discriminant formula. No novelty is attributed to these mechanisms.
2. **Nguyen-Dang, Taylor preprint v3**, `https://hexagonmath.org/pdf/2610.00527v3`. Lemmas 3.2–3.3, pp. 15–16, give the group criteria. Equations (4.13), (4.15), pp. 22–23, give the translated coefficients and discriminant. Appendix A.2, Lemma A.3 and equation (A.5), pp. 48–49, give the explicit threshold (10^6) for each parameter here.
3. **Müller (2013)**, *Permutation groups with a cyclic two-orbits subgroup and monodromy groups of Laurent polynomials*, *Annali della Scuola Normale Superiore di Pisa, Classe di Scienze* (5) **12**(2), 369–438, DOI `10.2422/2036-2145.201012_002`. Theorem 3.3 is printed on pp. 374–375. Primary PDF: `https://www.numdam.org/item/ASNSP_2013_5_12_2_369_0.pdf`.
4. **Ramanujan (1919)**, *A proof of Bertrand’s postulate*, *Journal of the Indian Mathematical Society* **11**, 181–182. §2, p. 182, gives the two-prime threshold 11 and three-prime threshold 17. Primary transcription: `https://ramanujan.sirinudi.org/Volumes/published/ram24.html`.
5. Marggraff through Levingston–Taylor, Theorem A, p. 125; Jordan through Jones (2014), Theorem 1.1, p. 159. Ramaré–Rumely, Theorems 1–2, p. 398, and Montgomery–Vaughan, Theorem 2, equation (1.10), p. 121, support the explicit analytic estimate.

The result is described as an **all-degree atlas extension of an existing half-integral method**, without a new general-method or historical-first claim. The two source preprints and the new atlas extension remain unrefereed.

## Critical mathematical checks

### Primitive Newton edges

The translated coefficients are ((-1)^j a\binom nj/(a+2j)). A selected prime (p>n) has a unique denominator (a+2j=p) and is a unit on all binomial multipliers. The root valuations have denominators equal to the edge lengths; hence each edge gives an irreducible, totally ramified local factor. Their degrees are smaller than (p). Tame inertia is cyclic and a generator acts transitively on each factor, yielding the simultaneous cycle type ((j)(n-j)). No unjustified separation of noncoprime cycles is made.

### All-degree irreducibility

For (a=-1,n\ge6), two Ramanujan primes give distinct indices above (n/2), so their permitted proper factor-degree sets are disjoint. The degree-five reduction modulo 13 is independently certified irreducible; degrees 2–4 are single-edge cases.

For (a=3,5,n\ge9), three distinct indices suffice even when some lie below (n/2): a proposed factor degree can correspond to at most two indices. Every smaller degree is covered by reciprocal Eisenstein, the translated cubic at (a=3,n=3), or the complete local table in the chapter.

### The repaired square-root endpoint issue

The initially proposed square-root bridge used (v<2j_{\min}), which only implies (v\le p_{\min}) when (a=-1). Each row in fact has (v=p_{\min}). At (n=v), the binomial multipliers are not units at this first prime, so its Newton argument cannot be used. The chapter explicitly handles all sixteen endpoints by prime-degree primitivity and a short supported cycle supplied by the second prime. The verifier checks this separately.

For (a=3,5), every bridge row has strict (p_{\min}>v), so the whole closed interval is valid without a special endpoint argument.

### Primitive group classification

The block divisor obstruction uses both block size and number of blocks, with a symmetric condition on the two factors. In Müller’s classification, shorter cycle length strictly between \(\sqrt n\) and \(n/2\) excludes every affine and almost simple exception for (n>64). In product action, every two-cycle element has both lengths divisible by \(\sqrt n\); a witness avoiding that divisor excludes the remaining action. The proof states its dependence on the finite simple group classification.

### Analytic estimate

The selected residues modulo 12 are \(\rho_{-1}=\rho_3=1\), \(\rho_5=7\). They make the indices coprime to six. A candidate divisor sharing a factor with (a) cannot divide the index either. Brun–Titchmarsh is applied only after restricting to divisors coprime to (6a), so its residue class is reduced. The union bound (0.05441n/\log n<0.0547n/\log n) is strict at the threshold. The local degrees satisfy the required strict square-root gap for all (n\ge10^6).

### Small groups

No unexpected exceptional group survives. The positive-parameter sextics have independently certified ((1,5)) and ((1,2,3)) reductions, forcing (S_6). For (a=3,n=14), a certified ((1,2,11)) reduction gives Jordan’s 11-cycle. All other degrees 5–64 have the explicit local coprime-cycle certificates except the seven separately settled square-root cases. Quartics have a 3-cycle and nonsquare discriminant; cubics have a transposition or negative discriminant.

### Exact sign and alternating degrees

The differential identity gives the exact discriminant, independently checked by Sylvester determinants. Its even-degree square class is ([(-1)^{n/2}a(a+2n)]). For (a=-1), it is negative or (3\pmod8). For (a=3,5), primality of (a) makes the square condition equivalent to (a+2n=a(2r+1)^2), hence (n=2ar(r+1)). Odd-degree interior two-cycle inertia has odd sign. Every small odd degree is separately included.

## Delivered files

- `half-integral-complete.html`: eight stable heading anchors, 243 strictly rendered KaTeX expressions, complete proof and finite tables.
- `half-integral-complete.json`: three new catalogue rows with explicit definitions and scope, exact source locators and unrefereed status.
- `check_half_integral_complete.py`: standalone standard-library verifier, no external data or network dependencies.
- `taylor-status-consistency.patch`: read-only prepared patch retiring stale claim labels in the two audited diagrams and related summaries; `git apply --check` passed when prepared.

Verifier output:

```text
48 three-prime rows
16 separate square-root prime-degree endpoints
170 ordinary small local witnesses
16 positive-parameter small irreducibility cases
18 modular factorizations
6,374 coefficient valuation checks
1,850 affine-identity coefficient checks
37 independent Sylvester discriminants
```

The finite tables overlap the analytic range at endpoints 1,430,461, 1,656,225 and 1,572,077. Finite identities verify normalizations and arithmetic inputs; they are not presented as a proof by extrapolation.
